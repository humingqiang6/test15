# Terraform configuration for a virtual machine instance.
# Note: The actual resource type depends on the cloud provider.
# Example below uses 'aws_instance' for AWS. Adjust accordingly for your provider.

resource "aws_instance" "example_vm" {
  ami           = "ami-0c55b159cbfafe1d0"  # Amazon Linux 2 AMI (us-east-1) - replace with appropriate AMI for your region
  instance_type = "t2.micro"               # Free tier eligible instance type

  tags = {
    Name = "ExampleVM"
  }
}