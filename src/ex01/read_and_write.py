def read_and_write(source='ds.csv', destination='ds.tsv'):
    with open(source, encoding='utf-8', newline='') as input_file:
        with open(destination, 'w', encoding='utf-8', newline='') as output_file:
            parts = input_file.read().split('"')
            for index in range(0, len(parts), 2):
                parts[index] = parts[index].replace(',', '\t')
            output_file.write('"'.join(parts))


if __name__ == '__main__':
    read_and_write()
