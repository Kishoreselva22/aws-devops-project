module "network" {
  source = "../../modules/network"
}

output "vpc_id" {
  value = module.network.vpc_id
}

output "public_subnet_ids" {
  value = module.network.public_subnet_ids
}

output "alb_sg_id" {
  value = module.network.alb_sg_id
}

output "ec2_sg_id" {
  value = module.network.ec2_sg_id
}

output "instance_id" {
  value = module.network.instance_id
}

output "instance_private_ip" {
  value = module.network.instance_private_ip
}
