import boto3

#fetch latest Ubuntu 22.04 LTS AMI ID from SSM Parameter Store and print it
ssm = boto3.client('ssm', region_name='us-west-2')
param_name = '/aws/service/canonical/ubuntu/server/22.04/stable/current/amd64/hvm/ebs-gp2/ami-id'
response = ssm.get_parameter(Name=param_name)
ami_id = response['Parameter']['Value']
print(f"Latest Ubuntu 22.04 LTS AMI ID: {ami_id}")