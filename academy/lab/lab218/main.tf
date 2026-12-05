terraform {
  required_providers {
    aws    = { source = "hashicorp/aws" }
    random = { source = "hashicorp/random" }
  }
}

provider "aws" { region = "us-east-1" }

variable "env" {
type    = string
  default = "dev"
}

variable "db_password" {
  type    = string
  default = "changeme"
}

resource "random_id" "suffix" { byte_length = 4 }

resource "aws_s3_bucket" "assets" {
  bucket = "lab218-cloudcart-${var.env_name}-${random_id.suffix.hex}"
  tags   = { Environment = var.env, App = "cloudcart" }
}

output "bucket_name" { value = aws_s3_bucket.assets.bucket }
