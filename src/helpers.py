from faker import Faker


def get_sign_up_data():
    fake = fake.Faker()
    email = fake.email()
    return email
