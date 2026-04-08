import boto3

region = 'ap-south-1'
tag_key = 'AutoStop'
tag_value = 'true'

ec2 = boto3.client('ec2', region_name=region)

def lambda_handler(event, context):
    try:
        print("Lambda triggered for STOP")

        response = ec2.describe_instances(
            Filters=[
                {'Name': f'tag:{tag_key}', 'Values': [tag_value]},
                {'Name': 'instance-state-name', 'Values': ['running']}
            ]
        )

        instance_ids = [
            instance['InstanceId']
            for reservation in response['Reservations']
            for instance in reservation['Instances']
        ]

        if not instance_ids:
            print("No running instances found with given tag")
            return

        ec2.stop_instances(InstanceIds=instance_ids)

        print(f"Stopped instances: {instance_ids}")

    except Exception as e:
        print(f"Error stopping instances: {str(e)}")