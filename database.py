import locale
from sys import argv
locale.setlocale(locale.LC_ALL, "en_US")
f_in = open(argv[1], "r")
lines = "".join(f_in.readlines())
import re
# split input from lines
def line(text):
    text_lines = []
    for i in text.split("\n"):
        text_lines.append(i)
    for j in text_lines:
        if j == "":  # delete remainders from previous line spaces
            text_lines.remove(j)
    return text_lines
# divide the words in the rows into tasks
def line_words(text, n):
    if n < len(lines):
        command = line(text)[n].split(" ", 2)
        action = command[0]
        table_name = command[1]
        details = command[2]
        return action, table_name, details
# create the table
def create(database, text, n):
    columns = []
    action, table_name, details = line_words(text, n)
    for i in details.split(","):
        columns.append(i)
    if not table_name in database:  # create dictionary with table name
        database[table_name] = {"columns": columns, "lines": []}  # "columns" are table headers,"lines" are table lines
        print("###################### CREATE #########################")
        print(f"Table '{table_name}' created with columns: {columns}")
        print("#######################################################\n")

def table(database, text, n):
    columns = []
    action, table_name, details = line_words(text, n)
    for row in details.split(","):
        columns.append(row)
    try:
        database[table_name]["lines"].append(columns)  # add words to table rows
        print("###################### INSERT #########################")
        columns = tuple(columns)
        print(f"Inserted into '{table_name}': {columns}\n")
        print("Table:", table_name)
        insert(database, text, n)
        print("#######################################################\n")
    except KeyError:  # notify if the table name is incorrect
        print("###################### INSERT #########################")
        print(f"Table {table_name} not found")
        columns = tuple(columns)
        print(f"Inserted into '{table_name}': {columns}")
        print("#######################################################\n")


def max_word(database, table_name, n):
    length_list = []
    if table_name in database:
        for number, word in enumerate(database[table_name]['columns']):
            length = 0
            for column in database[table_name]['lines']:
                if len(database[table_name]['columns'][number]) <= len(column[
                                                                           number]):  # ıf title name is smaller than the word,adjust the line width according to the word length
                    length = max(length, len(column[number]))
                else:
                    length = max(length, len(database[table_name]['columns'][
                                                 number]))  # ıf it is the other way around,adjust the line width according to the title length
            length_list.append(length)
        return length_list[n]


def column_length(database, table_name, n):
    return max_word(database, table_name, n) * "-"  # set the length of the lines according to the max_word function


def table_line(database, table_name):
    number = 0
    if table_name in database:
        columns = database[table_name]['columns']
        while number < len(columns):
            if number == 0:  # ıf at the beginning of the table rows
                print("+-%-s-+" % column_length(database, table_name, number), end="")
            elif number == len(columns) - 1:  # ıf it is the end of the line
                print("-%-s-" % column_length(database, table_name, number), end="")
            else:  # ıf it's in the middle
                print("-%-s-+" % column_length(database, table_name, number), end="")
            number += 1


def table_headers(database, table_name):
    if table_name in database:
        columns = database[table_name]['columns']
        number = 0
        while number < len(columns):
            if number == 0:  # ıf at the beginning of the table rows
                print("| %-*s |" % (max_word(database, table_name, number), columns[number]), end="")
            elif number == len(columns) - 1:  # ıf it is the end of the line
                print(" %-*s " % (max_word(database, table_name, number), columns[number]), end="")
            else:  # ıf it's in the middle
                print(" %-*s |" % (max_word(database, table_name, number), columns[number]), end="")
            number += 1


def table_rows(database, table_name, row):
    if table_name in database:
        columns = database[table_name]['columns']
        number = 0
        while number < len(columns):
            if number == 0:  # ıf at the beginning of the table rows
                print("| %-*s |" % (max_word(database, table_name, number), row[number]), end="")
            elif number == len(columns) - 1:  # ıf it is the end of the line
                print(" %-*s " % (max_word(database, table_name, number), row[number]), end="")
            else:  # ıf it's in the middle
                print(" %-*s |" % (max_word(database, table_name, number), row[number]), end="")
            number += 1


def insert(database, text, n):
    action, table_name, details = line_words(text, n)
    if table_name in database:
        l = database[table_name]['lines']
        table_line(database, table_name), print("+")
        table_headers(database, table_name), print("|")
        table_line(database, table_name), print("+")
        for i in l:
            table_rows(database, table_name, i), print("|")
        table_line(database, table_name), print("+")

def select(database, text, n):
    words = []
    action, table_name, details = line_words(text, n)
    for i in details.split(" WHERE "):
        words.append(i)
    columns = words[0].split(",")
    conditions = []
    for i in words[1].replace('"', '').split():
        word = i.strip(",{}:")
        conditions.append(word)
    n = 0
    condition_dict = {}
    while n < len(conditions):
        key = conditions[n]  # even numbered elements in the list:keys
        value = conditions[n + 1]  # odd numbered elements in the list:values
        condition_dict[key] = value
        n += 2
    try:
        if table_name not in database:
            raise KeyError
        if table_name in database:
            n = 0
            for key in condition_dict.keys():
                if key in database[table_name]['columns']:
                    n += 1
            if n != len(condition_dict.keys()):  # check that all words are in the table headers names
                for key in condition_dict.keys():
                    if key not in database[table_name]['columns']:
                        raise ValueError(f"Column {key} does not exist")
            if len(columns) > 1:
                n = 0
                for column in columns:
                    if column in database[table_name]['columns']:
                        n += 1
                if n != len(columns):  # check that all words are in the table headers names
                    for column in columns:
                        if column not in database[table_name]['columns']:
                            raise ValueError(f"Column {column} does not exist")
            if len(columns) == 1:
                if columns not in database[table_name]['columns']:
                    if "*" not in columns:
                        raise ValueError(f"Column {columns} does not exist")
    except ValueError as e:
        print("###################### SELECT #########################")
        print(f"{e}")
        print(f"Condition: {condition_dict}")
        print(f"Select result from '{table_name}': None")
        print("#######################################################\n")
    except KeyError:
        print("###################### SELECT #########################")
        print(f"Table {table_name} not found")
        print(f"Condition: {condition_dict}")
        print(f"Select result from '{table_name}': None")
        print("#######################################################\n")
    if table_name in database:
        n = 0
        column_number = 0
        for key in condition_dict.keys():
            if key in database[table_name]['columns']:
                n += 1
        for j in columns:
            if j in database[table_name]['columns'] or j == "*":
                column_number += 1
        if n == len(condition_dict.keys()):
            if column_number == len(columns):
                condition_line = []
                for row in database[table_name]['lines']:
                    match = True
                    for key, value in condition_dict.items():
                        c_index = database[table_name]['columns'].index(key)
                        if row[c_index] != value:
                            match = False
                            break
                    if match:
                        select_columns = []
                        for i in columns:
                            if i != "*":
                                col_index = database[table_name]['columns'].index(i)  # locate the column in the table
                                select_columns.append(row[col_index])
                            if i == "*":  # ıf all columns are selected
                                row_number = 0
                                while row_number < len(database[table_name]['columns']):
                                    select_columns.append(row[row_number])
                                    row_number += 1
                        condition_line.append(tuple(select_columns))
                # condition_line = list(set(condition_line))
                print("###################### SELECT #########################")
                print(f"Condition: {condition_dict}")
                print(f"Select result from '{table_name}': {condition_line}")
                print("#######################################################\n")


def update(database, text, n):
    words = []
    action, table_name, details = line_words(text, n)
    for i in details.split(" WHERE "):
        words.append(i)
    word0 = []
    for i in words[0].replace('"', '').split(","):
        word0.append(i)
    words0 = word0[0].strip("{}").split(":")
    key0, value0 = words0[0].strip(), words0[1].strip()
    dict0 = {key0: value0}  # part to be updated
    if len(word0) > 1:  # ıf there is more than one section to be updated
        words01 = word0[1].strip("{}").split(":")
        key01, value01 = words01[0].strip(), words01[1].strip()
        dict0 = {key0: value0, key01: value01}  # parts to be updated
        print(dict0)
    dict1 = {}  # update condition
    word1 = []
    for i in words[1].replace('"', '').split(","):
        word1.append(i)
    words1 = word1[0].strip("{}").split(":")
    key, value = words1[0].strip(), words1[1].strip()
    dict1[key] = value
    try:
        if table_name in database:
            number = 0
            for key in dict0.keys():
                if key in database[table_name]['columns']:
                    number += 1
            if number != len(dict0):  # check that all words are in the table headers names
                raise ValueError(f"Column {key} does not exist")
            for key in dict1.keys():  # check if the key of the condition dictionary is from table header names
                if key not in database[table_name]['columns']:
                    raise ValueError(f"Column {key} does not exist")
    except ValueError as e:
        if table_name in database:
            print("###################### UPDATE #########################")
            print(f"Updated '{table_name}' with {dict0} where {dict1}")
            print(e)
            print("0 rows updated.\n")
            print(f"Table: {table_name}")
            insert(database, text, n)
            print("#######################################################\n")
    try:
        if table_name not in database:
            raise KeyError
    except KeyError:
        print("###################### UPDATE #########################")
        print(f"Updated '{table_name}' with {dict0} where {dict1}")
        print(f"Table {table_name} not found")
        print("0 rows updated.")
        print("#######################################################\n")
    if table_name in database:
        for j in dict1.keys():
            if j in database[table_name]['columns']:
                column_index2 = database[table_name]['columns'].index(j)  # locate the column in the table
                print("###################### UPDATE #########################")
                print(f"Updated '{table_name}' with {dict0} where {dict1}")
                number_of_selected_rows = 0
                for i in database[table_name]['lines']:
                    if i[column_index2] == dict1[j]:
                        number_of_selected_rows += 1
                print(f"{number_of_selected_rows} rows updated.\n")
                print(f"Table: {table_name}")
                table_line(database, table_name), print("+")
                table_headers(database, table_name), print("|")
                table_line(database, table_name), print("+")
                for row in database[table_name]['lines']:
                    if row[column_index2] == dict1[j]:
                        for key in dict0.keys():
                            if len(dict0.keys()) == 1:
                                column_index0 = database[table_name]['columns'].index(
                                    key)  # locate the column in the table
                                row.remove(row[column_index0])
                                row.insert(column_index0, dict0[key])
                            if len(dict0.keys()) > 1:
                                column_index = database[table_name]['columns'].index(
                                    key)  # locate the column in the table
                                row.remove(row[column_index])
                                row.insert(column_index, dict0[key])
                    table_rows(database, table_name, row), print("|")
                table_line(database, table_name), print("+")
                print("#######################################################\n")

def delete(database, text, n):
    number = 0
    for i in line(text)[n].split(" "):
        number += 1
    if number <= 2:  # delete each line if there are no conditions
        number_of_row = 0
        table_n = line(text)[n].split(" ")[1]
        try:
            for i in database[table_n]['lines']:
                database[table_n]['lines'].remove(i)
                number_of_row += 1
            print("###################### DELETE #########################")
            print(f"Deleted from '{table_n}'")
            print(f"{number_of_row} rows deleted")
            print(f"Table: {table_n}")
            table_line(database, table_n), print("+")
            table_headers(database, table_n), print("|")
            table_line(database, table_n), print("+")
            print("######################################################\n")
        except KeyError:
            print("###################### DELETE #########################")
            print(f"Deleted from '{table_n}'")
            print(f"Table {table_n} not found")
            print("0 rows deleted.")
            print("######################################################\n")
    if number > 2:  # if the number greater than 2,the condition is specified
        word = []
        action, table_name, details = line_words(text, n)
        for i in details.split("{"):
            word.append(i)
        words = []
        for i in word[1].replace('"', '').split(","):
            words.append(i)
        words0 = words[0].strip("{}").split(":")  # conditions
        for i in words0[1]:
            if i in "0123456789":  # check if the condition is integer or not
                words0[1] = int(words0[1])
                w_dict0 = {}
                key, value = words0[0].strip(), words0[1]
                w_dict0[key] = value
            else:
                w_dict0 = {}
                key, value = words0[0].strip(), words0[1].strip()
                w_dict0[key] = value
        if len(words) > 1:
            words1 = words[1].strip("{}").split(":")
            for i in words1[1]:
                if i in "0123456789":  # check if the condition is integer or not
                    words1[1] = int(words1[1])
                    w_dict1 = {}
                    key, value = words1[0].strip(), words1[1]
                    w_dict1[key] = value
                else:
                    w_dict1 = {}
                    key, value = words1[0].strip(), words1[1].strip()
                    w_dict1[key] = value
        try:
            if table_name in database:
                if len(words) == 1:  # if there is one condition
                    for key in w_dict0.keys():
                        if key not in database[table_name]['columns']:
                            raise ValueError(
                                f"Deleted from '{table_name}' where {w_dict0}\nColumn {key} does not exist")
                if len(words) > 1:  # if there are more than one condition
                    for key in w_dict0.keys():
                        if key not in database[table_name]['columns']:
                            raise ValueError(
                                f"Deleted from '{table_name}' where {w_dict0, w_dict1}\nColumn {key} does not exist")
                    for key in w_dict1.keys():
                        if key not in database[table_name]['columns']:
                            raise ValueError(
                                f"Deleted from '{table_name}' where {w_dict0, w_dict1}\nColumn {key} does not exist")
        except ValueError as e:
            if table_name in database:
                print("###################### DELETE #########################")
                print(e)
                print("0 rows deleted.\n")
                print(f"Table: {table_name}")
                insert(database, text, n)
                print("#######################################################\n")
        try:
            if table_name not in database:
                if len(words) == 1:
                    raise KeyError(f"Deleted from '{table_name}' where {w_dict0}")
        except KeyError:
            print("###################### DELETE #########################")
            print(f"Deleted from '{table_name}' where {w_dict0}")
            print(f"Table {table_name} not found")
            print("0 rows deleted.")
            print("#######################################################\n")
        try:
            if len(words) > 1:
                raise KeyError(f"Deleted from '{table_name}' where {w_dict0, w_dict1}")
        except KeyError:
            print("###################### DELETE #########################")
            print(f"Deleted from '{table_name}' where {w_dict0}")
            print(f"Table {table_name} not found")
            print("0 rows deleted.")
            print("#######################################################\n")

        if table_name in database:
            number_of_selected_rows = 0
            if len(words) == 1:  # if there is one condition
                for j in w_dict0.keys():
                    if j in database[table_name]['columns']:
                        print("###################### DELETE #########################")
                        print(f"Deleted from '{table_name}' where {w_dict0}")
                        for key in w_dict0.keys():
                            column = database[table_name]['columns'].index(key)  # locate the column in the table
                            for i in database[table_name]['lines']:
                                for w in i[column]:
                                    if w in "0123456789":
                                        i[column] = int(i[column])
                                if i[column] == w_dict0[
                                    key]:  # if the value in the table row is equal to the value of the condition dictionary
                                    number_of_selected_rows += 1
                                    database[table_name]['lines'].remove(i)
                                i[column] = str(i[column])
                            print(f"{number_of_selected_rows} rows deleted.\n")
                            print(f"Table: {table_name}")
                            table_line(database, table_name), print("+")
                            table_headers(database, table_name), print("|")
                            table_line(database, table_name), print("+")
                            for i in database[table_name]['lines']:
                                table_rows(database, table_name, i), print("|")
                            table_line(database, table_name), print("+")
                            print("#######################################################\n")
            if len(words) > 1:  # if there are more than one condition
                keys = []
                for i in w_dict0.keys():
                    keys.append(i)
                for j in w_dict1.keys():
                    keys.append(j)
                if keys[0] in database[table_name]['columns']:
                    if keys[1] in database[table_name]['columns']:
                        column0 = database[table_name]['columns'].index(keys[0])  # locate the column in the table
                        column1 = database[table_name]['columns'].index(keys[1])  # locate the column in the table
                        print("###################### DELETE #########################")
                        print(f"Deleted from '{table_name}' where {w_dict0, w_dict1}")
                        for i in database[table_name]['lines']:
                            i = list(i)
                            if i[
                                column0] in w_dict0.values():  # if the value in the table row is equal to the value of the condition dictionary
                                if i[
                                    column1] in w_dict1.values():  # if the value in the table row is equal to the value of the condition dictionary
                                    for w in i[column0]:
                                        if w in "0123456789":
                                            i[column0] = int(i[column0])
                                    for w in i[column1]:
                                        if w in "0123456789":
                                            i[column1] = int(i[column1])
                                    number_of_selected_rows += 1
                                    database[table_name]['lines'].remove(i)
                            i[column0] = str(i[column0])
                            i[column1] = str(i[column1])
                        print(f"{number_of_selected_rows} rows deleted.\n")
                        print(f"Table: {table_name}")
                        table_line(database, table_name), print("+")
                        table_headers(database, table_name), print("|")
                        table_line(database, table_name), print("+")
                        for i in database[table_name]['lines']:
                            table_rows(database, table_name, i), print("|")
                        table_line(database, table_name), print("+")
                        print("#######################################################\n")

def count(database, text, n):
    word = []
    action, table_name, details = line_words(text, n)
    if details.split(" ")[1] == "*":  # count all rows if there is no table columns
        row = 0
        if table_name in database:
            for i in database[table_name]['lines']:
                row += 1
            print("###################### COUNT #########################")
            print(f"Count: {row}")
            print(f"Total number of entries in '{table_name}' is {row}")
            if n == len(line(text)) - 1:
                print("#######################################################")
            else:
                print("#######################################################\n")
    else:  # if there are selected columns
        for i in details.split("{"):
            word.append(i)
        words = []
        for i in word[1].replace('"', '').split(","):
            words.append(i)
        words0 = words[0].strip("{}").split(":")
        w_dict0 = {}
        key, value = words0[0].strip(), words0[1].strip()  # condition
        w_dict0[key] = value
        if len(words) > 1:  # if there are more than one condition
            words1 = words[1].strip("{}").split(":")
            w_dict1 = {}
            key, value = words1[0].strip(), words1[1].strip()
            w_dict1[key] = value
        try:
            if table_name not in database:
                raise KeyError
        except KeyError:
            print("###################### COUNT #########################")
            print(f"Table {table_name} not found")
            print(f"Total number of entries in '{table_name}' is 0")
            if n == len(line(text)) - 1:
                print("#######################################################")
            else:
                print("#######################################################\n")
        try:
            if table_name in database:
                for key in w_dict0.keys():  # condition
                    if key not in database[table_name]['columns']:
                        raise ValueError(f"Column {key} does not exist")
                if len(words) > 1:
                    for key in w_dict1.keys():  # if there are more than one condition
                        if key not in database[table_name]['columns']:
                            raise ValueError(f"Column {key} does not exist")
        except ValueError as e:
            if table_name in database:
                print("###################### COUNT #########################")
                print(e)
                print(f"Total number of entries in '{table_name}' is 0")
                if n == len(line(text)) - 1:
                    print("#######################################################")
                else:
                    print("#######################################################\n")
        if table_name in database:
            number_of_selected_rows = 0
            if len(words) > 1:  # if there are more than one condition
                keys = []  # condition list
                for i in w_dict0.keys():  # condition 1
                    keys.append(i)
                for j in w_dict1.keys():  # condition 2
                    keys.append(j)
                if keys[0] in database[table_name]['columns']:
                    if keys[1] in database[table_name]['columns']:
                        column0 = database[table_name]['columns'].index(keys[0])  # locate the column in the table
                        column1 = database[table_name]['columns'].index(keys[1])  # locate the column in the table
                        for i in database[table_name]['lines']:
                            i = list(i)
                            if i[column0] in w_dict0.values():
                                if i[column1] in w_dict1.values():  # if both conditions met
                                    number_of_selected_rows += 1
                        print("###################### COUNT #########################")
                        print(f"Count: {number_of_selected_rows}")
                        print(f"Total number of entries in '{table_name}' is {number_of_selected_rows}")
                        if n == len(line(text)) - 1:
                            print("#######################################################")
                        else:
                            print("#######################################################\n")
            if len(words) == 1:  # condition
                for key in w_dict0.keys():
                    if key in database[table_name]['columns']:
                        column = database[table_name]['columns'].index(key)  # locate the column in the table
                        for i in database[table_name]['lines']:
                            i = list(i)
                            if i[column] == value:  # if the condition is met
                                number_of_selected_rows += 1
                        print("###################### COUNT #########################")
                        print(f"Count: {number_of_selected_rows}")
                        print(f"Total number of entries in '{table_name}' is {number_of_selected_rows}")
                        if n == len(line(text)) - 1:
                            print("#######################################################")
                        else:
                            print("#######################################################\n")

def join(database, text, n):
    action, table_name, details = line_words(text, n)
    table_names = table_name.split(",")
    column = details.split()[1]
    try:
        number = 0
        for names in table_names:
            if names in database:
                number += 1
        if number != len(table_names):  # check if all table names in database
            for names in table_names:
                if names not in database:
                    raise ValueError(f"Table {names} does not exist")
    except ValueError as e:
        print("####################### JOIN ##########################")
        print(f"Join tables {table_names[0]} and {table_names[1]}")
        print(e)
        print("#######################################################\n")

    try:
        if table_names[0] in database:
            if table_names[1] in database:
                if not column in database[table_names[0]]['columns'] and database[table_names[1]][
                    'columns']:  # check that the table column is in both tables
                    raise KeyError
    except KeyError:
        print("####################### JOIN ##########################")
        print(f"Join tables {table_names[0]} and {table_names[1]}")
        print(f"Column {column} does not exist")
        print("#######################################################\n")

    n = 0
    for name in table_names:
        if name in database:
            if column in database[name]['columns']:
                n += 1
    if n == len(table_names):  # check if all table names in database
        if column in database[table_names[0]]['columns'] and database[table_names[1]]['columns']:
            column0 = database[table_names[0]]['columns'].index(column)  # locate the column in the table
            column1 = database[table_names[1]]['columns'].index(column)  # locate the column in the table
            print("####################### JOIN ##########################")
            print(f"Join tables {table_names[0]} and {table_names[1]}")
            equal = 0
            for i in database[table_names[0]]['lines']:
                for j in database[table_names[1]]['lines']:
                    if i[column0] == j[column1]:  # if the value in the two tables is equal to each other
                        equal += 1
            print(f"Join result ({equal} rows):\n")
            print("Table: Joined Table")
            joined_tables = []
            for i in database[table_names[0]]['lines']:
                for j in database[table_names[1]]['lines']:
                    if i[column0] == j[column1]:
                        joined_tables.append(i + j)  # combine two tables
            table_line(database, f'{table_names[0]}'), table_line(database, f'{table_names[1]}'), print("+")
            table_headers(database, f'{table_names[0]}'), table_headers(database, f'{table_names[1]}'), print("|")
            table_line(database, f'{table_names[0]}'), table_line(database, f'{table_names[1]}'), print("+")
            for row in joined_tables:
                table_rows(database, f'{table_names[0]}', row[:len(database[table_names[0]]['lines']) + 1]), table_rows(
                    database, f'{table_names[1]}',
                    row[len(database[table_names[0]]['lines']) + 1:len(joined_tables) + 2]), print("|")
            table_line(database, f'{table_names[0]}'), table_line(database, f'{table_names[1]}'), print("+")
            print("#######################################################\n")

def main():
    database = {}
    for i in range(len(line(lines))):
        action = line(lines)[i].split(" ")[0]
        if action == "CREATE_TABLE":
            create(database, lines, i)
        elif action == "INSERT":
            table(database, lines, i)
        elif action == "SELECT":
            select(database, lines, i)
        elif action == "UPDATE":
            update(database, lines, i)
        elif action == "DELETE":
            delete(database, lines, i)
        elif action == "COUNT":
            count(database, lines, i)
        elif action == "JOIN":
            join(database, lines, i)
            
if __name__ == "__main__":
    main()





