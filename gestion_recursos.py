import boto3
from botocore.exceptions import ClientError

# Configuración de clientes
# Learner Lab usa principalmente us-east-1
ec2_resource = boto3.resource('ec2', region_name='us-east-1')
s3_client = boto3.client('s3')

def listar_recursos_s3():
    print("--- Reporte de Buckets S3 ---")
    try:
        response = s3_client.list_buckets()
        for bucket in response['Buckets']:
            print(f"Bucket encontrado: {bucket['Name']}")
    except ClientError as e:
        print(f"Error al acceder a S3: {e}")

def monitorear_instancias_ec2():
    print("\n--- Monitoreo de Instancias EC2 ---")
    instancias = list(ec2_resource.instances.all())
    total = len(instancias)
    print(f"Total de instancias en el entorno: {total}")
    if total >= 9:
        print("ALERTA: Se ha alcanzado el límite de 9 instancias del Learner Lab.")
    else:
        print(f"Estado: OK. Puedes crear {9 - total} instancias más.")

if __name__ == "__main__":
    listar_recursos_s3()
    monitorear_instancias_ec2()
