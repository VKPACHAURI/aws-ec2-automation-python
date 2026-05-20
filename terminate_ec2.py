import boto3

ec2 = boto3.client('ec2')

instance_id = input("Enter EC2 Instance ID to terminate: ")

try:

    response = ec2.terminate_instances(
        InstanceIds=[instance_id]
    )

    print("EC2 instance terminated successfully")

except Exception as e:
    print(f"Error: {e}")

