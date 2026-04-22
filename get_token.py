from yandex_music import Client

def main():
    url, device_code = Client.generate_oauth_device_code()
    print("Зайди по ссылке и подтверди вход в аккаунт Яндекс.Музыки:")
    print(url)
    print()
    input("После подтверждения входа нажми Enter... ")

    token = Client.get_oauth_token_from_device_code(device_code)
    print("\nТвой токен:")
    print(token)

if __name__ == "__main__":
    main()
