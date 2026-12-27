import json
import subprocess
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AWS DevOps Infrastructure Dashboard")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE = [
    "aws",
    "--endpoint-url=http://localhost:4566",
    "--region", "us-east-1",
]

def aws_query(args):
    result = subprocess.run(
        BASE + args,
        capture_output=True,
        text=True,
        timeout=15,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "AWS CLI command failed")
    return json.loads(result.stdout or "{}")

def section(name, args):
    try:
        return {"name": name, "status": "success", "data": aws_query(args)}
    except Exception as error:
        return {"name": name, "status": "error", "error": str(error)}

@app.get("/api/health")
def health():
    return {"status": "online", "environment": "Floci Local AWS Emulator"}

@app.get("/api/dashboard")
def dashboard():
    results = {}

    commands = {
        "ec2": ["ec2", "describe-instances"],
        "vpcs": ["ec2", "describe-vpcs"],
        "subnets": ["ec2", "describe-subnets"],
        "internet_gateways": ["ec2", "describe-internet-gateways"],
        "route_tables": ["ec2", "describe-route-tables"],
        "security_groups": ["ec2", "describe-security-groups"],
        "s3": ["s3api", "list-buckets"],
        "iam_users": ["iam", "list-users"],
    }

    for key, args in commands.items():
        results[key] = section(key, args)

    if results["s3"]["status"] == "success":
        buckets = results["s3"]["data"].get("Buckets", [])
        versioning = []
        for bucket in buckets:
            name = bucket["Name"]
            try:
                data = aws_query([
                    "s3api", "get-bucket-versioning",
                    "--bucket", name
                ])
                versioning.append({
                    "bucket": name,
                    "status": data.get("Status", "Not enabled")
                })
            except Exception as error:
                versioning.append({
                    "bucket": name,
                    "status": "Could not retrieve",
                    "error": str(error)
                })
        results["s3_versioning"] = {
            "name": "s3_versioning",
            "status": "success",
            "data": versioning
        }

    return {
        "environment": "Floci Local AWS Emulator",
        "region": "us-east-1",
        "services": results
    }
