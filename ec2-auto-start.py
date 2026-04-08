import boto3

region = 'ap-south-1'
tag_key = 'AutoStart'
tag_value = 'true'

ec2 = boto3.client('ec2', region_name=region)

def lambda_handler(event, context):
    try:
        # Get instances with the tag
        response = ec2.describe_instances(
            Filters=[
                {'Name': f'tag:{tag_key}', 'Values': [tag_value]},
                {'Name': 'instance-state-name', 'Values': ['stopped']}
            ]
        )

        instance_ids = []

        for reservation in response['Reservations']:
            for instance in reservation['Instances']:
                instance_ids.append(instance['InstanceId'])

        if instance_ids:
            ec2.start_instances(InstanceIds=instance_ids)
            print(f"Started instances: {instance_ids}")
        else:
            print("No stopped instances found with given tag")

    except Exception as e:
        print(f"Error: {str(e)}")