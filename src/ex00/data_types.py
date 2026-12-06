def data_types():
    integer = 21
    text = 'Python'
    decimal = 3.14
    boolean = True
    sequence = []
    mapping = {}
    immutable_sequence = ()
    unique_values = set()
    values = (integer, text, decimal, boolean, sequence, mapping,
              immutable_sequence, unique_values)
    print('[' + ', '.join(type(value).__name__ for value in values) + ']')


if __name__ == '__main__':
    data_types()
