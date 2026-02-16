def register_user(name, reg_no, password):
    with open("data/users.txt", "a") as f:
        f.write(name + "," + reg_no + "," + password + "\n")


def user_exists(reg_no):
    try:
        with open("data/users.txt", "r") as f:
            for line in f:
                _, r, _ = line.strip().split(",")
                if r == reg_no:
                    return True
    except:
        pass
    return False


def login_user(reg_no, password):
    try:
        with open("data/users.txt", "r") as f:
            for line in f:
                _, r, p = line.strip().split(",")
                if r == reg_no and p == password:
                    return True
    except:
        pass
    return False
