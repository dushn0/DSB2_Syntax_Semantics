import sys


def letter_starter():
    with open('employees.tsv', encoding='utf-8') as employees:
        next(employees)
        for line in employees:
            name, surname, email = line.rstrip('\r\n').split('\t')
            if email.casefold() == sys.argv[1].casefold():
                print(
                    f'{name}, добро пожаловать в нашу команду! '
                    'Мы уверены, что работать вместе с тобой будет очень приятно. '
                    'Для нас это важно - мы стремимся, чтобы в компании '
                    'работались именно такие люди.'
                )
                return


if __name__ == '__main__':
    letter_starter()
