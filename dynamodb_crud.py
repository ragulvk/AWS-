# Simple DynamoDB CRUD demo using boto3 (table must exist)
import boto3

dynamo = boto3.resource('dynamodb')

TABLE_NAME = 'DemoTable'  # replace with your table

def put_item(pk, data):
    table = dynamo.Table(TABLE_NAME)
    table.put_item(Item={'pk': pk, 'data': data})
    print('PutItem done')

def get_item(pk):
    table = dynamo.Table(TABLE_NAME)
    r = table.get_item(Key={'pk': pk})
    print('GetItem:', r.get('Item'))

def delete_item(pk):
    table = dynamo.Table(TABLE_NAME)
    table.delete_item(Key={'pk': pk})
    print('DeleteItem done')

if __name__ == '__main__':
    put_item('user1', {'score': 100})
    get_item('user1')
    delete_item('user1')
