import boto3

ec2 = boto3.client('ec2')

try:

    response = ec2.describe_instances()

    stopped_instances = []

    for reservation in response['Reservations']:

        for instance in reservation['Instances']:

            state = instance['State']['Name']

            if state == "stopped":

                instance_id = instance['InstanceId']

                stopped_instances.append(instance_id)

                print(f"Stopped Instance Found: {instance_id}")

    if stopped_instances:

        ec2.start_instances(
            InstanceIds=stopped_instances
        )

        print("\nStarting all stopped instances...")

        for instance in stopped_instances:
            print(f"Started: {instance}")

    else:

        print("No stopped EC2 instances found.")

except Exception as e:

    print(f"Error: {e}")

