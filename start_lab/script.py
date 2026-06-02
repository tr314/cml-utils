import argparse
import time

from virl2_client import ClientLibrary

__doc__ = ''' Start all nodes in a lab. '''

def get_choice(
    message:str,
    prompt:str,
    choices:list
    )->int:

    while 1:
        print(message)
        for idx, choice in enumerate(choices):
           print(f'{idx}:{choice}')
        selection = input(prompt)
        if selection.isnumeric():
            if 0 <= int(selection) < len(choices):
                break
        print('Invalid selection. Please try again.')
    return int(selection)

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
        labs = client.all_labs()
        selected_lab = get_choice(
            'Choose a lab.',
            'Enter the number of your selection:', 
            labs
        )
        lab = labs[selected_lab]
       
        nodes = lab.nodes() 
        for node in nodes:
            while node.state != 'BOOTED':
                if node.state == 'STOPPED':
                    node.start()
                else:
                    time.sleep(2)


    except Exception as e:
        print('Exception while starting lab.')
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

