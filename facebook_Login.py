import os
import sys
from camoufox.sync_api import Camoufox
from dotenv import load_dotenv

load_dotenv()

main_folder = os.getcwd()

Base_url = 'https://web.facebook.com/'

FACEBOOK_EMAIL = os.getenv('FACEBOOK_EMAIL')
FACEBOOK_PASSWORD = os.getenv('FACEBOOK_PASSWORD')

storage_dir = os.path.join('SESSIONS','StorageCookies')
os.makedirs(storage_dir,exist_ok=True)

storage = os.path.join(main_folder,storage_dir,f'{FACEBOOK_EMAIL}.json')

with Camoufox(os=["windows", "macos", "linux"],humanize=2.0,locale="en-US") as browser:
    try:
        if os.path.isfile(storage):
            print('logging in with session')
            print('\n')
            page = browser.new_page(storage_state=storage)
            page.goto(Base_url,timeout=0)
            page.wait_for_timeout(5000)
            if page.locator("button[name='login']").is_visible():
                print('\nPlease update your Session login state details')
                page.close()
                os.remove(storage)
            else:         
                print('logged in with session')
        else:
            page = browser.new_page()
            page.wait_for_timeout(5000)
            page.goto(Base_url,timeout=0)
            page.wait_for_timeout(1000)
            page.get_by_role("textbox", name="Email address or phone number").click()
            page.keyboard.type(FACEBOOK_EMAIL)
            page.wait_for_timeout(3000)
            page.locator("input[name='pass']").click()
            page.keyboard.type(FACEBOOK_PASSWORD)
            page.wait_for_timeout(1000)
            page.locator("button[name='login']").click()
            page.wait_for_timeout(5000)
            print('logged in\n')

            page.context.storage_state(path=storage)
            print('Saved your login state details\n')
        

        page.wait_for_timeout(10000)
        
        # ---------------------
        page.close()

    except Exception as e:
        print(f'Error occured : {e}')
    except KeyboardInterrupt :
       print("\nOperation cancelled by user")
       sys.exit(1)