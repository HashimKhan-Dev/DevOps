# This tells Terraform WHERE to put its memory (.tfstate file)

terraform {
  backend "s3" {
    bucket         = "mycorp-devops-terraform-states" # 🪣 The name of the real S3 bucket
    key            = "dev/network-core.tfstate"       # 📂 The folder path and file name inside S3
    region         = "us-east-1"                      # 🌐 The AWS region where the bucket lives
    encrypt        = true                             # 🔐 Keeps your passwords encrypted inside S3

     # 🔒 ADD THIS SINGLE LINE TO TURN ON STATE LOCKING:
     dynamodb_table = "terraform-lock-table"
  }
}
#         -> 'terraform state rm'     (Forget a resource without deleting it from AWS)
#         -> 'terraform state import' (Adopt pre-existing infrastructure into code)
#         -> 'terraform state list'   (View all tracked resources)
