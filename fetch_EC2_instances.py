import boto3
from pprint import pprint
import json

ec2 = boto3.client('ec2')

#fetch all EC2 instances in the region
response = ec2.describe_instances()
#pprint(response)
for reservation in response["Reservations"]:
    pprint(reservation,sort_dicts=False)
    print('-' * 60)
print('-*-' * 20)
#print(json.dumps(response, indent=4))