def acronym(phrase):
    acronym = ''.join([word[0].upper() for word in phrase.split()])
    print("The acronym is:", acronym)

user_input = input("Enter a phrase here: ")
acronym(user_input)
