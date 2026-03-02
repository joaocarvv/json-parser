from parser import Parser

json_text = '''
{
  "usuario": {
    "nome": "Joao",
    "ativo": true
  },
  "notas": [10, 8, 7]
}
'''

parser = Parser(json_text)
result = parser.parse()

print(result)