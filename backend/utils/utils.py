from django.contrib.auth.models import Permission
from django.contrib.auth.models import Group, User
from products.models import Product
import os, sys, json

#=============================================================================
# Intended Usecase for this Script:
# $ python manage.py shell
"""
>>> from utils.utils import *
>>> create_super_staff_basic_users()
"""
#=============================================================================

def create_user(name='admin', password='1111', is_superuser=True, is_staff=True):
    u = User.objects.create_user(name, password=password)
    u.is_superuser = is_superuser
    u.is_staff = is_staff
    u.save()


def create_super_staff_basic_users():
    # Create superuser
    create_user()
    # Create staffuser
    create_user(name='staff', is_superuser=False)
    # Create a basicuser
    create_user(name='basic', is_superuser=False, is_staff=False)


def add_perms_to_group(groupname='staffs', app_level='products', model_level='product', perms=['add', 'change', 'view']):
    code_names = [f"{perm}_{model_level}" for perm in perms]
    default_permissions = Permission.objects.filter(content_type__app_label=f'{app_level}', codename__in=[*code_names])
    
    try:
        new_group = Group.objects.get(name=groupname)
    except:
        new_group = Group.objects.create(name=groupname)
    
    new_group.permissions.add(*default_permissions)

    # # delete an existing group
    # Group.objects.filter(name='YourGroupName').delete()


def add_user_to_group(group_name='staffs', user_name='staff'):

    group = Group.objects.get(name=user_name)
    user = User.objects.get(username=user_name)

    # add the user to a group
    user.groups.add(group)

def add_perms_to_user(username='staff', app_level='products', model_level='product', perms=['view']):
    """ Add model level permissions.
    """
    user = User.objects.get(username=username)
    code_names = [f"{perm}_{model_level}" for perm in perms]
    default_permissions = Permission.objects.filter(content_type__app_label=f'{app_level}', codename__in=[*code_names])
    user.user_permissions.add(*default_permissions)


def remove_perms_from_user(username='staff', app_level='inventory', model_level='product', perms=['view']):
    user = User.objects.get(username=username)
    code_names = [f"{perm}_{model_level}" for perm in perms]
    default_permissions = Permission.objects.filter(content_type__app_label=f'{app_level}', codename__in=[*code_names])
    user.user_permissions.remove(*default_permissions)

def add_products():
    from django.db import transaction
    from products.models import Product

    try:
        with transaction.atomic():
            # Delete all products
            Product.objects.all().delete()

        # Changes are committed automatically if no exception occurred within the 'with' block
    except Exception as e:
        # Handle exceptions and optionally rollback changes
        print(f"An error occurred: {e}")
        transaction.rollback()
    else:
        # Commit changes explicitly (optional, as changes are usually committed automatically)
        transaction.commit()

    for i in range(1, 10):
        product = Product(title = f'product-0{i}', content="", price=10)
        product.save()

#=============================================================================
def save_output_in_file(content, file_path=os.environ["DATA"] + "/rough/output.txt"):

    # Open the file in append mode
    with open(file_path, 'w') as file:
        # Redirect stdout to the file
        sys.stdout = file

        # Call the function whose output you want to append
        print(content)

        # Restore stdout to the original value
        sys.stdout = sys.__stdout__

def json_dump(file_path, data):
    # Serialize list into a json file
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)
#=============================================================================





#=============================================================================
#=============================================================================
def main():
    create_super_staff_basic_users()
    add_perms_to_group()
    add_user_to_group()
    add_perms_to_user()
    add_products()