import boto3

ec2 = boto3.client('ec2')

instance_id = input("please enter the valid instance id:  ")

try:
    response = ec2.start_instances(InstanceIds=[instance_id])

    print("EC2 instance start sucessfully")
except Exception as e:
    print(f"Error:{e}")


