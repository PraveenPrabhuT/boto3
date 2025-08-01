import boto3

#fetch and print all available key pairs in the region
ec2 = boto3.client('ec2', region_name='us-west-2')  
response = ec2.describe_key_pairs()
for key_pair in response['KeyPairs']:
    print(f"Key Name: {key_pair['KeyName']}")
    print(f"Key Fingerprint: {key_pair['KeyFingerprint']}")
    print('-' * 40)