# Definizione delle emoji
emoji_list = ["😏", "👉", "👌"]

# ciclo le emoji 
for emoji in emoji_list:
    rank = ord(emoji)  # Trova posizione in classifica (rank unicode)
    number = ord(emoji)  # Trova umero Unicode
    name = emoji.encode('unicode-escape').decode('utf-8')  # Trova nome Unicode
    emoji_im = f'{emoji}'

    print(f'Emoji: {emoji_im}')
    print(f'Posizione in classifica (rank unicode): {rank}')
    print(f'Numero Unicode: {number}')
    print(f'Nome Unicode: {name}')
    print()