import numpy as np

temperaturas = [
    np.array([

    [28, 31, 34, 33],
    [25, 27, 29, 28],
    [32, 35, 36, 34],
    [24, 26, 25, 27],
    ])
]

for temperatura in temperaturas:
    for info in temperatura:
        print(info)
    print()
linha_1 = temperaturas [0][0]
linha_2 = temperaturas [0][1]
linha_3 = temperaturas [0][2]
linha_4 = temperaturas [0][3]

media_1 = np.mean(temperaturas[0][0])
media_2 = np.mean(temperaturas[0][1])
media_3 = np.mean(temperaturas[0][2])
media_4 = np.mean(temperaturas[0][3])

temperatura_critica1 = temperaturas[0][0]
temperatura_critica2 = temperaturas[0][1]
temperatura_critica3 = temperaturas[0][2]
temperatura_critica4 = temperaturas[0][3]

total_criticos1 = np.sum(temperatura_critica1 >= 33)
total_criticos2 = np.sum(temperatura_critica2 >= 33)
total_criticos3 = np.sum(temperatura_critica3 >= 33)
total_criticos4 = np.sum(temperatura_critica4 >= 33)

print(f' Sala 1'
      f' {media_1}'
      f' {total_criticos1}')

print(f' Sala 2'
      f' {media_2}'
      f' {total_criticos2}')

print(f' Sala 3'
      f' {media_3}'
      f' {total_criticos3}')

print(f' Sala 4'
      f' {media_4}'
      f' {total_criticos4}')
print(f'Sala com maior risco é a sala 3')