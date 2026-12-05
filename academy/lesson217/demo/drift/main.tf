terraform {
  required_providers { aws = { source = "hashicorp/aws" } }
}
provider "aws" { region = "us-east-1" }
resource "aws_s3_bucket" "app" {
  bucket = "lab217-app-3321eb9a"
  tags   = { Environment = "dev" }
}

import {
  to = aws_s3_bucket.legacy
  id = "lab217-legacy-3321eb9a"
}
resource "aws_s3_bucket" "legacy" {
  bucket = "lab217-legacy-3321eb9a"
  tags   = { Owner = "ops" }
}
