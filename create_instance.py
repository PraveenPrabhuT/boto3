import boto3
from dotenv import load_dotenv
import os
from pprint import pprint
from botocore.exceptions import ClientError

from datetime import datetime
from dateutil import tz
ist = tz.gettz('Asia/Kolkata')

# Load the .env file and  Access the variables
load_dotenv()
AWS_REGION = os.getenv("AWS_REGION")

#fetch latest Ubuntu 22.04 LTS AMI ID from SSM Parameter Store and print it
def fetch_ami_id(region=AWS_REGION):
    ssm = boto3.client('ssm', region_name=region)
    param_name = '/aws/service/canonical/ubuntu/server/22.04/stable/current/amd64/hvm/ebs-gp2/ami-id'
    response = ssm.get_parameter(Name=param_name)
    ami_id = response['Parameter']['Value']
    print(f"Latest Ubuntu 22.04 LTS AMI ID: {ami_id}")
    return ami_id

#create a new EC2 Key Pair
def create_key_pair(key_name,region=AWS_REGION):
    try:
        ec2=boto3.client('ec2',region_name=region)
        response = ec2.create_key_pair(
        KeyName=key_name,
        KeyType='ed25519',
        KeyFormat='pem',
        DryRun=False
        )
        print(f"Key Pair '{key_name}' created successfully.")
        private_key = response['KeyMaterial']
        filename = f"{key_name}.pem"
        with open(filename, 'w') as file:
            file.write(private_key)
    except ClientError as e:
        print(e)
    

#fetch and print all available key pairs in the region
def fetch_key_pairs(region=AWS_REGION):
    ec2 = boto3.client('ec2', region_name=region)  
    response = ec2.describe_key_pairs()
    key_pairs=response['KeyPairs']
    for key_pair in key_pairs:
        print(f"Key Name: {key_pair['KeyName']} Key Type: {key_pair['KeyType']}")
        print(f"Key Fingerprint: {key_pair['KeyFingerprint']}")
        print("Time Created:", key_pair['CreateTime'].astimezone(ist))
        print('-' * 40)

#fetch all EC2 instances in the region
def fetch_ec2_instances(region=AWS_REGION):
    ec2 = boto3.client('ec2', region_name=region)
    response = ec2.describe_instances()
    print(response)
    print('-' * 40)

#launch an EC2 instance using the fetched AMI ID and a specified key pair
def create_ec2_instance():
    ami_id=fetch_ami_id()
    ec2 = boto3.client('ec2')
    response = ec2.run_instances(
        ImageId=ami_id,
        InstanceType='t3.micro',
        MinCount=1,
        MaxCount=1,
        KeyName='my-ec2-key'
    )
    print("EC2 Instance launched successfully:")
    print(response)
    print('-' * 40)

    #fetching the instance ID and waiting for it to be in 'running' state
    instance_id = response['Instances'][0]['InstanceId']
    print(f"Instance ID: {instance_id}")
    waiter = ec2.get_waiter('instance_running')
    print("Waiting for instance to enter 'running' state...")
    waiter.wait(InstanceIds=[instance_id])
    print("Instance is running!")

    response = ec2.describe_instances(InstanceIds=[instance_id])
    public_ip = response['Reservations'][0]['Instances'][0].get('PublicIpAddress')
    print("Public IP:", public_ip)

fetch_ami_id()
create_key_pair("test6")
fetch_key_pairs()