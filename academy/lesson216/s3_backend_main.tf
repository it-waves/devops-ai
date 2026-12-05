terraform {
  required_providers { random = { source = "hashicorp/random" } }
  backend "s3" {
    bucket       = "lab216-tfstate-xxxxxxxx"
    key          = "cloudcart/prod/terraform.tfstate"
    region       = "us-east-1"
    use_lockfile = true
  }
}
resource "random_pet" "suffix" {}
output "pet" { value = random_pet.suffix.id }
resource "terraform_data" "slow" {
  provisioner "local-exec" { command = "sleep 25" }
}
