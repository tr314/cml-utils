import argparse

from virl2_client import ClientLibrary

__doc__ = ''' Display attributes of commonly used objects. '''

def main(
        url:str,
        user:str,
        password:str
        )->int:
    try:
        client = ClientLibrary(
            url,
            user,
            password,
            ssl_verify=False
        )
        print('Successfully connected to API.')
    except Exception as e:
        print('Exception while connecting to API.')
        print(e)
        return 1
   
    try:
        print('=' * 79)
        print('Displaying client attributes...')
        print('-' * 79)
        for attr in dir(client):
            print(attr)

        print('=' * 79)
        print('Displaying lab attributes...')
        print('-' * 79)
        lab = client.all_labs()[0]
        for attr in dir(lab):
            print(attr)

        print('=' * 79)
        print('Displaying node attributes...')
        print('-' * 79)
        node = lab.nodes()[0]
        for attr in dir(node):
            print(attr)
        print('-' * 79)

    except Exception as e:
        print('Exception while displaying attributes.')
        print(e)
        return 1
   
    return 0

    

if __name__ == '__main__':
    parser = argparse.ArgumentParser()

    parser.add_argument('url', type=str, help='CML url.')
    parser.add_argument('user',type=str, help='CML username.')
    parser.add_argument('password',type=str, help='CML user password.')

    args = parser.parse_args()

    main(
        args.url,
        args.user,
        args.password
    )

