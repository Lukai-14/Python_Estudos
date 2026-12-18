MEDIA_MINIMA = 6;

nota1 = float(input("Digite a primeira nota: "));
nota2 = float(input("Digite a segunda nota: "));
nota3 = float(input("Digite a terceira nota: "));

soma = nota1 + nota2 + nota3;

media = soma / 3;

print("A média das notas é: ", media);

if media >= MEDIA_MINIMA:
    print("Aprovado");  

else:
    print("Reprovado");