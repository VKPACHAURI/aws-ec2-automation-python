import boto3

ec2 = boto3.client('ec2')

instance_id = input('please enter the valid instanceid:   ')

try:
     response = ec2.stop_instances(InstanceIds = [instance_id])
     print("instance sucessfully stop")
except Exception as e:
    print(f"error: {e}")
    

