import boto3

ec2 = boto3.resource('ec2')

try:

    instances = ec2.create_instances(
        ImageId='ami-0f58b397bc5c1f2e8',
        MinCount=1,
        MaxCount=1,
        InstanceType='t2.micro',
        KeyName='paramiko'
    )

    print("EC2 instance created successfully")

    for instance in instances:
        print(f"Instance ID: {instance.id}")

except Exception as e:

    print(f"Error: {e}")
