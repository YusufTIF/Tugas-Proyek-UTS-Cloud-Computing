import boto3

# Menghubungkan ke Cloud Lokal (LocalStack)
# Port 4566 adalah gerbang utama LocalStack
URL_CLOUD = "http://localhost:4566"

# Inisialisasi 2 Service
s3 = boto3.client('s3', endpoint_url=URL_CLOUD, region_name="us-east-1")
sns = boto3.client('sns', endpoint_url=URL_CLOUD, region_name="us-east-1")

def main():
    print("--- MEMULAI APLIKASI CLOUD UTS ---")
    
    try:
        # SERVICE 1: S3 (Penyimpanan)
        bucket_name = "wadah-data-uts"
        s3.create_bucket(Bucket=bucket_name)
        print(f"[OK] Service 1: Bucket '{bucket_name}' berhasil dibuat.")

        # SERVICE 2: SNS (Notifikasi)
        topic = sns.create_topic(Name="NotifikasiUTS")
        topic_arn = topic['TopicArn']
        sns.publish(TopicArn=topic_arn, Message="Halo Pak Dosen, Aplikasi Cloud Berhasil!")
        print(f"[OK] Service 2: Notifikasi log berhasil dikirim.")
        
        print("--- STATUS: SUKSES ---")
    except Exception as e:
        print(f"Ada error: {e}")

if __name__ == "__main__":
    main()