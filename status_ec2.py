import boto3

ec2 = boto3.client('ec2')

instance_id = input("Enter EC2 Instance ID: ")

try:

    response = ec2.describe_instances(
        InstanceIds=[instance_id]
    )

    for reservation in response['Reservations']:

        for instance in reservation['Instances']:

            print("=================================")
            print(f"Instance ID   : {instance['InstanceId']}")
            print(f"State         : {instance['State']['Name']}")
            print(f"Instance Type : {instance['InstanceType']}")

            if 'PublicIpAddress' in instance:
                print(f"Public IP     : {instance['PublicIpAddress']}")

            if 'PrivateIpAddress' in instance:
                print(f"Private IP    : {instance['PrivateIpAddress']}")

except Exception as e:

    print(f"Error: {e}")
