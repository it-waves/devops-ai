terraform {
  required_providers {
    local  = { source = "hashicorp/local" }
    random = { source = "hashicorp/random" }
  }
}

module "dev" {
  source    = "./modules/shop"
  shop_name = "cloudcart-dev"
}

module "prod" {
  source    = "./modules/shop"
  shop_name = "cloudcart-prod"
}

output "dev_file" {
  value = module.dev.file_name
}

output "prod_file" {
  value = module.prod.file_name
}
