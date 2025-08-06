import qrcode

def generate_qr(link: str, filename: str = "qrcode.png"):
    # Generate QR Code
    qr = qrcode.make(link)
    qr.save(filename)
    print(f"QR code saved as {filename}")

if __name__ == "__main__":
    # Example link (you can change it)
    url = input("Enter the URL to generate QR code: ").strip()
    
    if url.startswith("http://") or url.startswith("https://"):
        generate_qr(url)
    else:
        print("❌ Please enter a valid URL starting with http:// or https://")