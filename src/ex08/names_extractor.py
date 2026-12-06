import sys


def names_extractor():
    with open(sys.argv[1], encoding='utf-8') as source:
        with open('employees.tsv', 'w', encoding='utf-8', newline='') as output:
            output.write('Name\tSurname\tEmail\n')
            for line in source:
                email = line.strip()
                name, surname = email.split('@', 1)[0].split('.', 1)
                output.write(f'{name.capitalize()}\t{surname.capitalize()}\t{email}\n')


if __name__ == '__main__':
    names_extractor()
