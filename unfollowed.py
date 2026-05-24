# reads in followers/following text files
# params: file name
# returns: list of users from text file
def read_users(f_name):
    users = []
    with open(f_name, 'r', encoding='utf-8') as f_in:
        for line in f_in:
            users.append(line.strip('\n'))

    return users

# compares an account's followers and following to find users who are not following back
# params: text files including copy-pasted lists of followers and following lists
# returns: list of users that the given account is following who are not following back
def find_unfollowed(followers_in, following_in):
    followers = read_users(followers_in)
    following = read_users(following_in)
    unfollowed = []

    for follow in following:
        if follow not in followers:
            unfollowed.append(follow)
    
    return unfollowed

unfollowed = find_unfollowed('followers.txt', 'following.txt')

# displays username and name of users the given account is one-sided following
print('Unfollowed: ')
for user in unfollowed:
    print(user)