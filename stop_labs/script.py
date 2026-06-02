import argparse

from virl2_client import ClientLibrary

__doc__ = ''' Stop labs selected by user, or all labs. '''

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
        pass

    except Exception as e:
        pass
   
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

