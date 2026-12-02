"""
Builds the site: the developer page, and the privacy policy of Whose Bag? in six languages.

    python3 build.py

The policy text lives below, one block per language; edit it here and rebuild, never the HTML.
"""

import html
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
DEVELOPER = "Barış Kantar"
EMAIL = "bariskantar@gmail.com"
UPDATED = {"en": "2 December 2026", "tr": "2 Aralık 2026", "es": "2 de diciembre de 2026",
           "pt": "2 de dezembro de 2026", "de": "2. Dezember 2026", "fr": "2 décembre 2026"}
GOOGLE_PARTNERS = "https://policies.google.com/technologies/partner-sites"
GOOGLE_PRIVACY = "https://policies.google.com/privacy"
UNITY_PRIVACY = "https://unity.com/legal/privacy-policy"
APPLE_PRIVACY = "https://www.apple.com/legal/privacy/"

# Order of the language switcher; English sits at the folder root.
LANGS = [("en", "English"), ("tr", "Türkçe"), ("es", "Español"), ("pt", "Português (BR)"), ("de", "Deutsch"), ("fr", "Français")]
HTML_LANG = {"en": "en", "tr": "tr", "es": "es", "pt": "pt-BR", "de": "de", "fr": "fr"}

# Each policy: a title, the "last updated" label, and sections of (heading, [paragraphs]).
# Paragraphs may hold {email}, {google_partners}, {google_privacy}, {unity_privacy}, {apple_privacy} links
# and a **bold** lead-in. A list in place of a paragraph is a numbered list.
P = {
    "en": {
        "title": "Privacy Policy",
        "updated": "Last updated",
        "intro": "This policy explains what information the game Whose Bag? (“the game”) uses, why, and the choices you have. The game is made by {developer}, an independent developer (“I”, “me”).",
        "sections": [
            ("What the game keeps on your device", [
                "Your progress, coins, settings (sound, language) and whether you have bought “Remove ads” are saved on your device. The game has no sign-in and never asks for your name, email address or other contact details. What the game sends to its own server is listed below, under “The game server and your player account”.",
            ]),
            ("Advertising (Google AdMob)", [
                "The game shows ads through Google AdMob, a service of Google. To show and measure ads and to prevent fraud, Google may collect: your device’s advertising identifier (on iOS, only if you allow tracking), your IP address, device and app information such as model, operating system and language, an approximate location derived from your IP address, and how you interact with ads.",
                "Where the law requires it (the European Economic Area, the United Kingdom and Switzerland), personalised ads are only shown with your consent. Without it, Google shows non-personalised ads. How Google uses this information is explained at {google_partners} and in {google_privacy_link}.",
            ]),
            ("Game statistics (Google Analytics for Firebase)", [
                "To see which levels are too hard and how the game is played, the game sends events to Google Analytics for Firebase, a service of Google: when a level starts, is finished or runs out of time, which option you pick when time runs out (extra time, try again, an easier version) and how full the suitcase was. With these events Firebase collects a random identifier for this installation of the game, device and app information such as model, system version, language and app version, an approximate location (country and region) derived from your IP address, and session details such as when and for how long you play.",
                "Firebase is not used for advertising: the game does not let it read your advertising identifier or use this data for ads. I see the statistics only as totals and charts, never with your name or contact details. They are kept for 14 months. See {google_privacy_link}.",
                "The game also downloads some of its settings, such as prices in coins and how often ads appear, from Firebase Remote Config, another Google service; for this it sends the same installation identifier and app details.",
            ]),
            ("The game server and your player account", [
                "When you first open the game with an internet connection, it quietly creates a player account on my own game server (hosted by Railway). There is no sign-in, and I never ask for your name, email address or phone number. The server stores:",
                [
                    "A random player ID created for the game, and a secret key the app uses to identify itself (the key is stored only as a one-way hash).",
                    "Your username (a random one at first; you can change it in Settings), and any username reports you send or receive.",
                    "Your platform (iOS or Android), the app version, the game’s language, the level you were on when the account was created, and the days on which the app contacted the server.",
                    "Your league points, your weekly results and the coin rewards owed to you.",
                    "Records of your in-app purchases: the product, the store’s transaction ID, the store’s receipt and the amount paid.",
                    "If you allow notifications: your device’s push notification address, the game’s language and your time-zone offset (so that notifications arrive in your language and at a reasonable hour).",
                ],
                "I use this data to run the game’s features (usernames, the weekly league, rewards, checking purchases) and to count active players and sales. It is not sold, not shared with advertisers and not used for tracking. No advertising identifier is stored on the server. Your IP address is used only briefly to limit abuse and is not stored with your data; the hosting provider’s own request logs may keep it for a limited time. The data is kept for as long as your account exists.",
                "**Deleting your data:** In the game, open Settings → “Delete my data”. Your account is deleted from the server at once, together with your username, league points, results and rewards. Purchase records are kept for accounting and tax obligations, but without any link to you. Your progress and coins on your phone are not affected; the next time you open the game, a new account with a new random ID is created. If you cannot use that option, write to {email} with your username in the game and I will delete the account.",
            ]),
            ("Your choices", [
                "If you are in the EEA, the UK or Switzerland, the game asks for your consent the first time it starts. You can change your answer at any time in the game: Settings → Ad privacy choices.",
                "On iPhone and iPad, iOS asks whether the game may track you. You can change this at any time in the device’s Settings → Privacy & Security → Tracking. You can also reset your advertising identifier in your device settings.",
                "Buying “Remove ads” stops the ads shown between levels. Rewarded ads, which you choose to watch for a hint or extra time, stay available.",
            ]),
            ("In-app purchases", [
                "Purchases are made through the App Store (iPhone and iPad) or Google Play (Android) and processed by Apple or Google. I never receive your payment details. The game uses Unity In-App Purchasing by Unity Technologies to talk to the store; it checks your purchases on your device. With each purchase, Unity also receives the product, its price and currency, the transaction number, device identifiers (on iOS, such as the identifier for vendor, and the advertising identifier if you allow tracking) and device details such as model, system version and language, which Unity uses for purchase analytics. See {apple_privacy_link}, {google_privacy_link} and {unity_privacy_link}.",
            ]),
            ("Children", [
                "The game is not directed at children under 13, and I do not knowingly collect personal information from them.",
            ]),
            ("Keeping and deleting data", [
                "Deleting the game deletes everything it saved on your device. Information collected by Google is kept and deleted under Google’s own policy; game statistics are deleted after 14 months. Deleting the game does not delete your account on the game server; see “Deleting your data” above.",
            ]),
            ("Changes", [
                "If this policy changes, the new version will be posted on this page with a new date.",
            ]),
            ("Contact", [
                "Questions about privacy: {email}",
            ]),
        ],
        "google_privacy": "Google’s Privacy Policy",
        "apple_privacy": "Apple’s Privacy Policy",
        "unity_privacy": "Unity’s Privacy Policy",
    },
    "tr": {
        "title": "Gizlilik Politikası",
        "updated": "Son güncelleme",
        "intro": "Bu politika, Whose Bag? (Kayıp Bagaj) oyununun (“oyun”) hangi bilgileri neden kullandığını ve senin hangi seçeneklerin olduğunu açıklar. Oyunu bağımsız geliştirici {developer} (“ben”) yapıyor.",
        "sections": [
            ("Oyunun cihazında sakladıkları", [
                "İlerlemen, jetonların, ayarların (ses, dil) ve “Reklamları kaldır”ı alıp almadığın cihazında saklanır. Oyunda giriş yapılmaz; oyun adını, e-posta adresini ya da başka bir iletişim bilgini hiçbir zaman istemez. Oyunun kendi sunucusuna gönderdikleri aşağıda, “Oyun sunucusu ve oyuncu hesabın” başlığında yazıyor.",
            ]),
            ("Reklamlar (Google AdMob)", [
                "Oyun reklamları Google’ın hizmeti olan Google AdMob üzerinden gösterir. Reklamları göstermek, ölçmek ve sahtekârlığı önlemek için Google şunları toplayabilir: cihazının reklam kimliği (iOS’ta yalnızca izlemeye izin verirsen), IP adresin, model, işletim sistemi ve dil gibi cihaz ve uygulama bilgileri, IP adresinden çıkarılan yaklaşık konum ve reklamlarla etkileşimin.",
                "Yasanın gerektirdiği yerlerde (Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre) kişiselleştirilmiş reklamlar yalnızca onayınla gösterilir; onay vermezsen Google kişiselleştirilmemiş reklam gösterir. Google’ın bu bilgileri nasıl kullandığı {google_partners} adresinde ve {google_privacy_link} içinde anlatılıyor.",
            ]),
            ("Oyun istatistikleri (Google Analytics for Firebase)", [
                "Hangi bölümlerin fazla zor olduğunu ve oyunun nasıl oynandığını görmek için oyun, Google’ın hizmeti olan Google Analytics for Firebase’e olaylar gönderir: bir bölüm başladığında, bittiğinde ya da süre dolduğunda, süre dolunca hangi seçeneği seçtiğin (ek süre, tekrar dene, daha kolay versiyon) ve bavulun ne kadar dolu olduğu. Firebase bu olaylarla birlikte oyunun bu kurulumu için rastgele bir kimlik, model, sistem sürümü, dil ve uygulama sürümü gibi cihaz ve uygulama bilgileri, IP adresinden çıkarılan yaklaşık konum (ülke ve bölge) ve ne zaman, ne kadar süre oynadığın gibi oturum bilgilerini toplar.",
                "Firebase reklam için kullanılmaz: oyun onun reklam kimliğini okumasına ya da bu verileri reklam için kullanmasına izin vermez. İstatistikleri yalnızca toplamlar ve grafikler olarak görürüm, hiçbir zaman adın ya da iletişim bilgilerinle birlikte değil. 14 ay saklanır. Bkz. {google_privacy_link}.",
                "Oyun ayrıca jeton fiyatları ve reklamların ne sıklıkla çıktığı gibi bazı ayarlarını Google’ın bir başka hizmeti olan Firebase Remote Config’ten indirir; bunun için aynı kurulum kimliğini ve uygulama bilgilerini gönderir.",
            ]),
            ("Oyun sunucusu ve oyuncu hesabın", [
                "Oyunu internet bağlantısıyla ilk açtığında oyun, kendi oyun sunucumda (barındırma hizmeti: Railway) sessizce bir oyuncu hesabı açar. Giriş yapman gerekmez; adını, e-posta adresini ya da telefon numaranı sormam. Sunucuda şunlar tutulur:",
                [
                    "Oyun için üretilmiş rastgele bir oyuncu kimliği ve uygulamanın kendini tanıtmak için kullandığı gizli bir anahtar (anahtar yalnızca geri çevrilemeyen bir özet olarak saklanır).",
                    "Kullanıcı adın (önce rastgele bir ad verilir, Ayarlar’dan değiştirebilirsin) ve gönderdiğin ya da hakkında gönderilen kullanıcı adı şikâyetleri.",
                    "Platformun (iOS ya da Android), uygulamanın sürümü, oyunun dili, hesap açıldığında bulunduğun bölüm ve uygulamanın sunucuya bağlandığı günler.",
                    "Lig puanların, haftalık sonuçların ve sana verilecek jeton ödülleri.",
                    "Uygulama içi satın almalarının kaydı: ürün, mağazanın işlem numarası, mağazanın makbuzu ve ödenen tutar.",
                    "Bildirimlere izin verirsen: cihazının bildirim adresi, oyunun dili ve saat diliminin farkı (bildirimler senin dilinde ve uygun bir saatte gelsin diye).",
                ],
                "Bu bilgileri oyunun özelliklerini çalıştırmak (kullanıcı adı, haftalık lig, ödüller, satın almaların doğrulanması) ve etkin oyuncu ile satış sayılarını görmek için kullanırım. Satılmaz, reklamcılarla paylaşılmaz ve takip için kullanılmaz. Sunucuda hiçbir reklam kimliği saklanmaz. IP adresin kötüye kullanımı sınırlamak için yalnızca kısa süre kullanılır, verilerinle birlikte saklanmaz; barındırma hizmetinin kendi istek günlüklerinde sınırlı bir süre kalabilir. Bilgiler hesabın durduğu sürece tutulur.",
                "**Verilerini silmek:** Oyunda Ayarlar → “Verilerimi sil”. Hesabın sunucudan hemen silinir; kullanıcı adın, lig puanların, sonuçların ve ödüllerin de onunla gider. Satın alma kayıtları muhasebe ve vergi yükümlülükleri için saklanır, ama seninle hiçbir bağları kalmaz. Telefondaki ilerlemen ve jetonların silinmez; oyunu bir sonraki açışında yeni bir rastgele kimlikle yeni bir hesap açılır. Bu seçeneği kullanamıyorsan oyundaki kullanıcı adınla {email} adresine yaz; hesabını ben silerim.",
            ]),
            ("Seçeneklerin", [
                "AEA’da, Birleşik Krallık’ta ya da İsviçre’deysen oyun ilk açılışta onayını sorar. Cevabını oyunda istediğin zaman değiştirebilirsin: Ayarlar → Reklam gizlilik seçenekleri.",
                "iPhone ve iPad’de iOS, oyunun seni izleyip izleyemeyeceğini sorar. Bunu istediğin zaman cihazın Ayarlar → Gizlilik ve Güvenlik → İzleme bölümünden değiştirebilirsin. Reklam kimliğini de cihaz ayarlarından sıfırlayabilirsin.",
                "“Reklamları kaldır”ı satın almak bölüm aralarındaki reklamları kapatır. İpucu ya da ek süre için kendi isteğinle izlediğin ödüllü reklamlar kullanılabilir kalır.",
            ]),
            ("Uygulama içi satın almalar", [
                "Satın almalar iPhone ve iPad’de App Store, Android’de Google Play üzerinden yapılır ve Apple ya da Google tarafından işlenir; ödeme bilgilerin bana hiçbir zaman ulaşmaz. Oyun mağazayla konuşmak için Unity Technologies’in Unity In-App Purchasing kitaplığını kullanır; satın almalarını cihazında doğrular. Her satın almada Unity ayrıca ürünü, fiyatını ve para birimini, işlem numarasını, cihaz kimliklerini (iOS’ta satıcı kimliği gibi; izlemeye izin verdiysen reklam kimliği de) ve model, sistem sürümü, dil gibi cihaz bilgilerini alır; bunları satın alma analizleri için kullanır. Bkz. {apple_privacy_link}, {google_privacy_link} ve {unity_privacy_link}.",
            ]),
            ("Çocuklar", [
                "Oyun 13 yaşından küçük çocuklara yönelik değildir ve onlardan bilerek kişisel bilgi toplamam.",
            ]),
            ("Verilerin saklanması ve silinmesi", [
                "Oyunu silmek, cihazında sakladığı her şeyi siler. Google’ın topladığı bilgiler Google’ın kendi politikasına göre saklanır ve silinir; oyun istatistikleri 14 ay sonra silinir. Oyunu silmek sunucudaki hesabını silmez; bunun için yukarıdaki “Verilerini silmek” paragrafına bak.",
            ]),
            ("Değişiklikler", [
                "Bu politika değişirse yeni hâli bu sayfada yeni tarihle yayınlanır.",
            ]),
            ("İletişim", [
                "Gizlilikle ilgili soruların için: {email}",
            ]),
        ],
        "google_privacy": "Google Gizlilik Politikası",
        "apple_privacy": "Apple Gizlilik Politikası",
        "unity_privacy": "Unity Gizlilik Politikası",
    },
    "es": {
        "title": "Política de privacidad",
        "updated": "Última actualización",
        "intro": "Esta política explica qué información usa el juego Whose Bag? (“el juego”), para qué y qué opciones tienes. El juego lo hace {developer}, un desarrollador independiente (“yo”).",
        "sections": [
            ("Lo que el juego guarda en tu dispositivo", [
                "Tu progreso, tus monedas, tus ajustes (sonido, idioma) y si compraste “Quitar anuncios” se guardan en tu dispositivo. El juego no tiene inicio de sesión y nunca te pide tu nombre, correo electrónico ni otros datos de contacto. Lo que el juego envía a su propio servidor se detalla más abajo, en “El servidor del juego y tu cuenta de jugador”.",
            ]),
            ("Publicidad (Google AdMob)", [
                "El juego muestra anuncios a través de Google AdMob, un servicio de Google. Para mostrar y medir anuncios y prevenir fraudes, Google puede recopilar: el identificador de publicidad de tu dispositivo (en iOS, solo si permites el rastreo), tu dirección IP, información del dispositivo y de la app como modelo, sistema operativo e idioma, una ubicación aproximada obtenida de tu IP y cómo interactúas con los anuncios.",
                "Donde la ley lo exige (Espacio Económico Europeo, Reino Unido y Suiza), los anuncios personalizados solo se muestran con tu consentimiento; sin él, Google muestra anuncios no personalizados. Cómo usa Google esta información se explica en {google_partners} y en la {google_privacy_link}.",
            ]),
            ("Estadísticas del juego (Google Analytics for Firebase)", [
                "Para ver qué niveles son demasiado difíciles y cómo se juega, el juego envía eventos a Google Analytics for Firebase, un servicio de Google: cuando un nivel empieza, se completa o se acaba el tiempo, qué opción eliges cuando se acaba el tiempo (tiempo extra, reintentar, una versión más fácil) y cuánto se llenó la maleta. Con estos eventos, Firebase recopila un identificador aleatorio de esta instalación del juego, información del dispositivo y de la app como modelo, versión del sistema, idioma y versión de la app, una ubicación aproximada (país y región) obtenida de tu IP y datos de sesión como cuándo y cuánto tiempo juegas.",
                "Firebase no se usa para publicidad: el juego no le permite leer tu identificador de publicidad ni usar estos datos para anuncios. Solo veo las estadísticas como totales y gráficos, nunca con tu nombre ni tus datos de contacto. Se conservan 14 meses. Consulta la {google_privacy_link}.",
                "El juego también descarga algunos de sus ajustes, como los precios en monedas y la frecuencia de los anuncios, de Firebase Remote Config, otro servicio de Google; para ello envía el mismo identificador de instalación y los datos de la app.",
            ]),
            ("El servidor del juego y tu cuenta de jugador", [
                "La primera vez que abres el juego con conexión a internet, este crea en silencio una cuenta de jugador en mi propio servidor del juego (alojado por Railway). No hace falta iniciar sesión y nunca te pido tu nombre, tu correo electrónico ni tu número de teléfono. El servidor guarda:",
                [
                    "Un identificador de jugador aleatorio creado para el juego y una clave secreta con la que la app se identifica (la clave solo se guarda como un hash irreversible).",
                    "Tu nombre de usuario (al principio uno aleatorio; puedes cambiarlo en Ajustes) y las denuncias de nombres de usuario que envíes o recibas.",
                    "Tu plataforma (iOS o Android), la versión de la app, el idioma del juego, el nivel en el que estabas cuando se creó la cuenta y los días en que la app se conectó al servidor.",
                    "Tus puntos de liga, tus resultados semanales y las recompensas en monedas que te correspondan.",
                    "El registro de tus compras dentro de la app: el producto, el número de transacción de la tienda, el recibo de la tienda y el importe pagado.",
                    "Si permites las notificaciones: la dirección de notificaciones de tu dispositivo, el idioma del juego y la diferencia de tu zona horaria (para que las notificaciones lleguen en tu idioma y a una hora razonable).",
                ],
                "Uso estos datos para que funcionen las funciones del juego (nombres de usuario, la liga semanal, recompensas, la comprobación de compras) y para contar jugadores activos y ventas. No se venden, no se comparten con anunciantes y no se usan para rastrearte. En el servidor no se guarda ningún identificador publicitario. Tu dirección IP solo se usa brevemente para limitar abusos y no se guarda con tus datos; los registros de peticiones del proveedor de alojamiento pueden conservarla durante un tiempo limitado. Los datos se conservan mientras exista tu cuenta.",
                "**Borrar tus datos:** En el juego, abre Ajustes → “Borrar mis datos”. Tu cuenta se borra del servidor al instante, junto con tu nombre de usuario, tus puntos de liga, tus resultados y tus recompensas. Los registros de compras se conservan por obligaciones contables y fiscales, pero sin ningún vínculo contigo. Tu progreso y tus monedas en el teléfono no se ven afectados; la próxima vez que abras el juego se creará una cuenta nueva con un nuevo identificador aleatorio. Si no puedes usar esa opción, escribe a {email} con tu nombre de usuario en el juego y borraré la cuenta.",
            ]),
            ("Tus opciones", [
                "Si estás en el EEE, el Reino Unido o Suiza, el juego te pide tu consentimiento la primera vez que se abre. Puedes cambiar tu respuesta cuando quieras en el juego: Ajustes → Opciones de privacidad de anuncios.",
                "En iPhone y iPad, iOS te pregunta si el juego puede rastrearte. Puedes cambiarlo cuando quieras en Ajustes del dispositivo → Privacidad y seguridad → Rastreo. También puedes restablecer tu identificador de publicidad en los ajustes del dispositivo.",
                "Comprar “Quitar anuncios” elimina los anuncios entre niveles. Los anuncios con recompensa, que eliges ver para obtener una pista o tiempo extra, siguen disponibles.",
            ]),
            ("Compras dentro de la app", [
                "Las compras se hacen en el App Store (iPhone y iPad) o en Google Play (Android) y las procesa Apple o Google; nunca recibo tus datos de pago. El juego usa Unity In-App Purchasing, de Unity Technologies, para comunicarse con la tienda; verifica tus compras en tu dispositivo. Con cada compra, Unity también recibe el producto, su precio y moneda, el número de transacción, identificadores del dispositivo (en iOS, como el identificador de proveedor y, si permites el rastreo, el identificador de publicidad) y datos del dispositivo como modelo, versión del sistema e idioma, que usa para analizar las compras. Consulta la {apple_privacy_link}, la {google_privacy_link} y la {unity_privacy_link}.",
            ]),
            ("Menores", [
                "El juego no está dirigido a menores de 13 años y no recopilo a sabiendas información personal de ellos.",
            ]),
            ("Conservación y eliminación de datos", [
                "Al borrar el juego se borra todo lo que guardó en tu dispositivo. La información que recopila Google se conserva y elimina según la política de Google; las estadísticas del juego se borran a los 14 meses. Borrar el juego no borra tu cuenta en el servidor del juego; consulta “Borrar tus datos” más arriba.",
            ]),
            ("Cambios", [
                "Si esta política cambia, la nueva versión se publicará en esta página con una nueva fecha.",
            ]),
            ("Contacto", [
                "Preguntas sobre privacidad: {email}",
            ]),
        ],
        "google_privacy": "Política de privacidad de Google",
        "apple_privacy": "Política de privacidad de Apple",
        "unity_privacy": "Política de privacidad de Unity",
    },
    "pt": {
        "title": "Política de Privacidade",
        "updated": "Última atualização",
        "intro": "Esta política explica quais informações o jogo Whose Bag? (“o jogo”) usa, para quê e quais escolhas você tem. O jogo é feito por {developer}, um desenvolvedor independente (“eu”).",
        "sections": [
            ("O que o jogo guarda no seu dispositivo", [
                "Seu progresso, suas moedas, suas configurações (som, idioma) e se você comprou “Remover anúncios” ficam salvos no seu dispositivo. O jogo não tem login e nunca pede seu nome, e-mail ou outros dados de contato. O que o jogo envia ao seu próprio servidor está descrito mais abaixo, em “O servidor do jogo e a sua conta de jogador”.",
            ]),
            ("Publicidade (Google AdMob)", [
                "O jogo mostra anúncios pelo Google AdMob, um serviço do Google. Para exibir e medir anúncios e evitar fraudes, o Google pode coletar: o identificador de publicidade do seu dispositivo (no iOS, só se você permitir o rastreamento), seu endereço IP, informações do dispositivo e do app como modelo, sistema operacional e idioma, uma localização aproximada obtida pelo IP e como você interage com os anúncios.",
                "Onde a lei exige (Espaço Econômico Europeu, Reino Unido e Suíça), anúncios personalizados só são exibidos com o seu consentimento; sem ele, o Google mostra anúncios não personalizados. Como o Google usa essas informações está explicado em {google_partners} e na {google_privacy_link}.",
            ]),
            ("Estatísticas do jogo (Google Analytics for Firebase)", [
                "Para ver quais fases estão difíceis demais e como o jogo é jogado, o jogo envia eventos ao Google Analytics for Firebase, um serviço do Google: quando uma fase começa, é concluída ou o tempo acaba, qual opção você escolhe quando o tempo acaba (tempo extra, tentar de novo, uma versão mais fácil) e quanto a mala estava cheia. Com esses eventos, o Firebase coleta um identificador aleatório desta instalação do jogo, informações do aparelho e do app como modelo, versão do sistema, idioma e versão do app, uma localização aproximada (país e região) obtida pelo seu IP e dados da sessão, como quando e por quanto tempo você joga.",
                "O Firebase não é usado para publicidade: o jogo não permite que ele leia seu identificador de publicidade nem use esses dados para anúncios. Vejo as estatísticas apenas como totais e gráficos, nunca com seu nome ou dados de contato. Elas são guardadas por 14 meses. Veja a {google_privacy_link}.",
                "O jogo também baixa algumas configurações, como os preços em moedas e a frequência dos anúncios, do Firebase Remote Config, outro serviço do Google; para isso envia o mesmo identificador de instalação e os dados do app.",
            ]),
            ("O servidor do jogo e a sua conta de jogador", [
                "Na primeira vez que você abre o jogo com conexão à internet, ele cria discretamente uma conta de jogador no meu próprio servidor do jogo (hospedado pela Railway). Não é preciso fazer login, e eu nunca peço seu nome, e-mail ou número de telefone. O servidor guarda:",
                [
                    "Um identificador de jogador aleatório criado para o jogo e uma chave secreta com a qual o app se identifica (a chave é guardada apenas como um hash irreversível).",
                    "Seu nome de usuário (no início, um aleatório; você pode mudá-lo em Configurações) e as denúncias de nomes de usuário que você enviar ou receber.",
                    "Sua plataforma (iOS ou Android), a versão do app, o idioma do jogo, a fase em que você estava quando a conta foi criada e os dias em que o app se conectou ao servidor.",
                    "Seus pontos de liga, seus resultados semanais e as recompensas em moedas devidas a você.",
                    "O registro das suas compras no app: o produto, o número da transação na loja, o recibo da loja e o valor pago.",
                    "Se você permitir notificações: o endereço de notificações do seu aparelho, o idioma do jogo e a diferença do seu fuso horário (para que as notificações cheguem no seu idioma e num horário adequado).",
                ],
                "Uso esses dados para fazer funcionar os recursos do jogo (nomes de usuário, a liga semanal, recompensas, a verificação de compras) e para contar jogadores ativos e vendas. Eles não são vendidos, não são compartilhados com anunciantes e não são usados para rastreamento. Nenhum identificador de publicidade é guardado no servidor. Seu endereço IP é usado só por pouco tempo para limitar abusos e não é guardado com seus dados; os registros de requisições do próprio serviço de hospedagem podem mantê-lo por um tempo limitado. Os dados são mantidos enquanto sua conta existir.",
                "**Apagar seus dados:** No jogo, abra Configurações → “Apagar meus dados”. Sua conta é apagada do servidor na hora, junto com seu nome de usuário, pontos de liga, resultados e recompensas. Os registros de compras são mantidos por obrigações contábeis e fiscais, mas sem nenhum vínculo com você. Seu progresso e suas moedas no celular não são afetados; na próxima vez que você abrir o jogo, uma nova conta com um novo identificador aleatório é criada. Se você não conseguir usar essa opção, escreva para {email} com seu nome de usuário no jogo e eu apago a conta.",
            ]),
            ("Suas escolhas", [
                "Se você estiver no EEE, no Reino Unido ou na Suíça, o jogo pede seu consentimento na primeira vez em que é aberto. Você pode mudar sua resposta quando quiser no jogo: Configurações → Opções de privacidade de anúncios.",
                "No iPhone e no iPad, o iOS pergunta se o jogo pode rastrear você. Você pode mudar isso quando quiser em Ajustes do dispositivo → Privacidade e Segurança → Rastreamento. Também pode redefinir o identificador de publicidade nos ajustes do dispositivo.",
                "Comprar “Remover anúncios” acaba com os anúncios entre as fases. Os anúncios com recompensa, que você escolhe assistir para ganhar uma dica ou tempo extra, continuam disponíveis.",
            ]),
            ("Compras no app", [
                "As compras são feitas pela App Store (iPhone e iPad) ou pelo Google Play (Android) e processadas pela Apple ou pelo Google; eu nunca recebo seus dados de pagamento. O jogo usa o Unity In-App Purchasing, da Unity Technologies, para se comunicar com a loja; ele verifica suas compras no seu dispositivo. A cada compra, a Unity também recebe o produto, o preço e a moeda, o número da transação, identificadores do dispositivo (no iOS, como o identificador de fornecedor e, se você permitir o rastreamento, o identificador de publicidade) e dados do aparelho como modelo, versão do sistema e idioma, que usa para analisar as compras. Veja a {apple_privacy_link}, a {google_privacy_link} e a {unity_privacy_link}.",
            ]),
            ("Crianças", [
                "O jogo não é direcionado a crianças menores de 13 anos, e eu não coleto intencionalmente informações pessoais delas.",
            ]),
            ("Guarda e exclusão de dados", [
                "Apagar o jogo apaga tudo o que ele salvou no seu dispositivo. As informações coletadas pelo Google são guardadas e excluídas conforme a política do próprio Google; as estatísticas do jogo são excluídas após 14 meses. Apagar o jogo não apaga sua conta no servidor do jogo; veja “Apagar seus dados” acima.",
            ]),
            ("Alterações", [
                "Se esta política mudar, a nova versão será publicada nesta página com uma nova data.",
            ]),
            ("Contato", [
                "Dúvidas sobre privacidade: {email}",
            ]),
        ],
        "google_privacy": "Política de Privacidade do Google",
        "apple_privacy": "Política de Privacidade da Apple",
        "unity_privacy": "Política de Privacidade da Unity",
    },
    "de": {
        "title": "Datenschutzerklärung",
        "updated": "Zuletzt aktualisiert",
        "intro": "Diese Erklärung beschreibt, welche Informationen das Spiel Whose Bag? („das Spiel“) verwendet, wozu und welche Wahlmöglichkeiten du hast. Das Spiel stammt von {developer}, einem unabhängigen Entwickler („ich“).",
        "sections": [
            ("Was das Spiel auf deinem Gerät speichert", [
                "Dein Fortschritt, deine Münzen, deine Einstellungen (Ton, Sprache) und ob du „Werbung entfernen“ gekauft hast, werden auf deinem Gerät gespeichert. Das Spiel hat keine Anmeldung und fragt nie nach deinem Namen, deiner E-Mail-Adresse oder anderen Kontaktdaten. Was das Spiel an seinen eigenen Server sendet, steht weiter unten unter „Der Spielserver und dein Spielerkonto“.",
            ]),
            ("Werbung (Google AdMob)", [
                "Das Spiel zeigt Werbung über Google AdMob, einen Dienst von Google. Um Werbung anzuzeigen, zu messen und Betrug zu verhindern, kann Google Folgendes erheben: die Werbe-ID deines Geräts (unter iOS nur, wenn du Tracking erlaubst), deine IP-Adresse, Geräte- und App-Informationen wie Modell, Betriebssystem und Sprache, einen aus der IP-Adresse abgeleiteten ungefähren Standort sowie deine Interaktionen mit Werbung.",
                "Wo das Gesetz es verlangt (Europäischer Wirtschaftsraum, Vereinigtes Königreich und Schweiz), wird personalisierte Werbung nur mit deiner Einwilligung gezeigt; ohne sie zeigt Google nicht personalisierte Werbung. Wie Google diese Informationen nutzt, steht unter {google_partners} und in der {google_privacy_link}.",
            ]),
            ("Spielstatistiken (Google Analytics for Firebase)", [
                "Um zu sehen, welche Level zu schwer sind und wie das Spiel gespielt wird, sendet das Spiel Ereignisse an Google Analytics for Firebase, einen Dienst von Google: wenn ein Level beginnt, geschafft wird oder die Zeit abläuft, welche Option du wählst, wenn die Zeit abläuft (Extrazeit, nochmal, eine leichtere Version), und wie voll der Koffer war. Mit diesen Ereignissen erhebt Firebase eine zufällige Kennung dieser Installation des Spiels, Geräte- und App-Informationen wie Modell, Systemversion, Sprache und App-Version, einen aus deiner IP-Adresse abgeleiteten ungefähren Standort (Land und Region) sowie Sitzungsdaten, etwa wann und wie lange du spielst.",
                "Firebase wird nicht für Werbung genutzt: Das Spiel erlaubt ihm weder, deine Werbe-ID zu lesen, noch diese Daten für Werbung zu verwenden. Ich sehe die Statistiken nur als Summen und Diagramme, nie mit deinem Namen oder deinen Kontaktdaten. Sie werden 14 Monate gespeichert. Siehe {google_privacy_link}.",
                "Außerdem lädt das Spiel einige Einstellungen, etwa Münzpreise und wie oft Werbung erscheint, von Firebase Remote Config, einem weiteren Dienst von Google; dafür sendet es dieselbe Installationskennung und App-Angaben.",
            ]),
            ("Der Spielserver und dein Spielerkonto", [
                "Wenn du das Spiel zum ersten Mal mit Internetverbindung öffnest, legt es unauffällig ein Spielerkonto auf meinem eigenen Spielserver an (gehostet bei Railway). Du musst dich nicht anmelden, und ich frage nie nach deinem Namen, deiner E-Mail-Adresse oder deiner Telefonnummer. Auf dem Server werden gespeichert:",
                [
                    "Eine zufällige, für das Spiel erzeugte Spieler-ID und ein geheimer Schlüssel, mit dem sich die App ausweist (der Schlüssel wird nur als nicht umkehrbarer Hash gespeichert).",
                    "Dein Benutzername (zuerst ein zufälliger; du kannst ihn in den Einstellungen ändern) sowie Meldungen zu Benutzernamen, die du sendest oder die dich betreffen.",
                    "Deine Plattform (iOS oder Android), die App-Version, die Sprache des Spiels, das Level, auf dem du warst, als das Konto angelegt wurde, und die Tage, an denen die App den Server kontaktiert hat.",
                    "Deine Ligapunkte, deine Wochenergebnisse und die Münzbelohnungen, die dir zustehen.",
                    "Aufzeichnungen deiner In-App-Käufe: das Produkt, die Transaktionsnummer des Stores, der Kaufbeleg des Stores und der bezahlte Betrag.",
                    "Wenn du Benachrichtigungen erlaubst: die Push-Adresse deines Geräts, die Sprache des Spiels und die Abweichung deiner Zeitzone (damit Benachrichtigungen in deiner Sprache und zu einer passenden Uhrzeit ankommen).",
                ],
                "Ich nutze diese Daten, um die Funktionen des Spiels bereitzustellen (Benutzernamen, die Wochenliga, Belohnungen, die Prüfung von Käufen) und um aktive Spieler und Verkäufe zu zählen. Sie werden nicht verkauft, nicht an Werbetreibende weitergegeben und nicht zum Tracking verwendet. Auf dem Server wird keine Werbe-ID gespeichert. Deine IP-Adresse wird nur kurz verwendet, um Missbrauch zu begrenzen, und nicht mit deinen Daten gespeichert; in den Anfrageprotokollen des Hosting-Anbieters kann sie für begrenzte Zeit verbleiben. Die Daten werden aufbewahrt, solange dein Konto besteht.",
                "**Deine Daten löschen:** Öffne im Spiel Einstellungen → „Meine Daten löschen“. Dein Konto wird sofort vom Server gelöscht, zusammen mit deinem Benutzernamen, deinen Ligapunkten, Ergebnissen und Belohnungen. Kaufaufzeichnungen werden aus buchhalterischen und steuerlichen Gründen aufbewahrt, jedoch ohne jede Verbindung zu dir. Dein Fortschritt und deine Münzen auf dem Telefon bleiben erhalten; wenn du das Spiel das nächste Mal öffnest, wird ein neues Konto mit einer neuen zufälligen ID angelegt. Wenn du diese Option nicht nutzen kannst, schreib mit deinem Benutzernamen im Spiel an {email}, und ich lösche das Konto.",
            ]),
            ("Deine Wahlmöglichkeiten", [
                "Wenn du dich im EWR, im Vereinigten Königreich oder in der Schweiz befindest, fragt das Spiel beim ersten Start nach deiner Einwilligung. Du kannst deine Antwort jederzeit im Spiel ändern: Einstellungen → Werbe-Datenschutzoptionen.",
                "Auf iPhone und iPad fragt iOS, ob das Spiel dich tracken darf. Das kannst du jederzeit in den Geräteeinstellungen unter Datenschutz & Sicherheit → Tracking ändern. Deine Werbe-ID kannst du ebenfalls in den Geräteeinstellungen zurücksetzen.",
                "Der Kauf von „Werbung entfernen“ beendet die Werbung zwischen den Levels. Belohnte Werbung, die du freiwillig für einen Tipp oder zusätzliche Zeit ansiehst, bleibt verfügbar.",
            ]),
            ("In-App-Käufe", [
                "Käufe laufen über den App Store (iPhone und iPad) oder über Google Play (Android) und werden von Apple bzw. Google abgewickelt; deine Zahlungsdaten erhalte ich nie. Das Spiel nutzt Unity In-App Purchasing von Unity Technologies, um mit dem Store zu kommunizieren; es prüft deine Käufe auf deinem Gerät. Bei jedem Kauf erhält Unity außerdem das Produkt, Preis und Währung, die Transaktionsnummer, Gerätekennungen (unter iOS etwa die Anbieter-ID und, wenn du Tracking erlaubst, die Werbe-ID) sowie Geräteangaben wie Modell, Systemversion und Sprache und nutzt sie für Kaufanalysen. Siehe {apple_privacy_link}, {google_privacy_link} und {unity_privacy_link}.",
            ]),
            ("Kinder", [
                "Das Spiel richtet sich nicht an Kinder unter 13 Jahren, und ich erhebe nicht wissentlich personenbezogene Daten von ihnen.",
            ]),
            ("Speicherung und Löschung", [
                "Wenn du das Spiel löschst, wird alles gelöscht, was es auf deinem Gerät gespeichert hat. Von Google erhobene Informationen werden nach Googles eigener Richtlinie gespeichert und gelöscht; Spielstatistiken werden nach 14 Monaten gelöscht. Das Löschen des Spiels löscht nicht dein Konto auf dem Spielserver; siehe oben „Deine Daten löschen“.",
            ]),
            ("Änderungen", [
                "Wenn sich diese Erklärung ändert, wird die neue Fassung mit neuem Datum auf dieser Seite veröffentlicht.",
            ]),
            ("Kontakt", [
                "Fragen zum Datenschutz: {email}",
            ]),
        ],
        "google_privacy": "Datenschutzerklärung von Google",
        "apple_privacy": "Datenschutzrichtlinie von Apple",
        "unity_privacy": "Datenschutzrichtlinie von Unity",
    },
    "fr": {
        "title": "Politique de confidentialité",
        "updated": "Dernière mise à jour",
        "intro": "Cette politique explique quelles informations le jeu Whose Bag? (« le jeu ») utilise, pourquoi, et quels choix tu as. Le jeu est créé par {developer}, développeur indépendant (« je »).",
        "sections": [
            ("Ce que le jeu garde sur ton appareil", [
                "Ta progression, tes pièces, tes réglages (son, langue) et le fait d’avoir acheté « Supprimer les pubs » sont enregistrés sur ton appareil. Aucune connexion n’est nécessaire, et le jeu ne demande jamais ton nom, ton adresse e-mail ni d’autres coordonnées. Ce que le jeu envoie à son propre serveur est décrit plus bas, dans « Le serveur du jeu et ton compte de joueur ».",
            ]),
            ("Publicité (Google AdMob)", [
                "Le jeu affiche des publicités via Google AdMob, un service de Google. Pour afficher et mesurer les publicités et lutter contre la fraude, Google peut collecter : l’identifiant publicitaire de ton appareil (sur iOS, seulement si tu autorises le suivi), ton adresse IP, des informations sur l’appareil et l’app comme le modèle, le système d’exploitation et la langue, une localisation approximative déduite de ton IP, et tes interactions avec les publicités.",
                "Là où la loi l’exige (Espace économique européen, Royaume-Uni et Suisse), les publicités personnalisées ne sont affichées qu’avec ton consentement ; sans lui, Google affiche des publicités non personnalisées. L’utilisation de ces informations par Google est expliquée sur {google_partners} et dans la {google_privacy_link}.",
            ]),
            ("Statistiques du jeu (Google Analytics for Firebase)", [
                "Pour voir quels niveaux sont trop difficiles et comment on joue, le jeu envoie des événements à Google Analytics for Firebase, un service de Google : quand un niveau commence, est réussi ou que le temps est écoulé, l’option que tu choisis quand le temps est écoulé (temps supplémentaire, réessayer, une version plus facile) et le taux de remplissage de la valise. Avec ces événements, Firebase collecte un identifiant aléatoire de cette installation du jeu, des informations sur l’appareil et l’app comme le modèle, la version du système, la langue et la version de l’app, une localisation approximative (pays et région) déduite de ton IP, et des données de session comme le moment et la durée de jeu.",
                "Firebase n’est pas utilisé pour la publicité : le jeu ne lui permet ni de lire ton identifiant publicitaire ni d’utiliser ces données pour des publicités. Je vois ces statistiques uniquement sous forme de totaux et de graphiques, jamais avec ton nom ou tes coordonnées. Elles sont conservées 14 mois. Voir la {google_privacy_link}.",
                "Le jeu télécharge aussi certains réglages, comme les prix en pièces et la fréquence des publicités, depuis Firebase Remote Config, un autre service de Google ; pour cela il envoie le même identifiant d’installation et les informations de l’app.",
            ]),
            ("Le serveur du jeu et ton compte de joueur", [
                "La première fois que tu ouvres le jeu avec une connexion internet, il crée discrètement un compte de joueur sur mon propre serveur de jeu (hébergé par Railway). Aucune connexion n’est nécessaire, et je ne demande jamais ton nom, ton adresse e-mail ni ton numéro de téléphone. Le serveur conserve :",
                [
                    "Un identifiant de joueur aléatoire créé pour le jeu, et une clé secrète avec laquelle l’app s’identifie (la clé n’est conservée que sous forme d’empreinte irréversible).",
                    "Ton pseudo (d’abord un pseudo aléatoire ; tu peux le changer dans Réglages), ainsi que les signalements de pseudos que tu envoies ou qui te concernent.",
                    "Ta plateforme (iOS ou Android), la version de l’app, la langue du jeu, le niveau où tu étais à la création du compte, et les jours où l’app a contacté le serveur.",
                    "Tes points de ligue, tes résultats hebdomadaires et les récompenses en pièces qui te sont dues.",
                    "L’historique de tes achats intégrés : le produit, le numéro de transaction de la boutique, le reçu de la boutique et le montant payé.",
                    "Si tu autorises les notifications : l’adresse de notification de ton appareil, la langue du jeu et le décalage de ton fuseau horaire (pour que les notifications arrivent dans ta langue et à une heure raisonnable).",
                ],
                "J’utilise ces données pour faire fonctionner le jeu (pseudos, ligue hebdomadaire, récompenses, vérification des achats) et pour compter les joueurs actifs et les ventes. Elles ne sont pas vendues, pas partagées avec des annonceurs et pas utilisées pour te suivre. Aucun identifiant publicitaire n’est conservé sur le serveur. Ton adresse IP n’est utilisée que brièvement pour limiter les abus et n’est pas conservée avec tes données ; les journaux de requêtes de l’hébergeur peuvent la garder pendant une durée limitée. Les données sont conservées tant que ton compte existe.",
                "**Supprimer tes données :** Dans le jeu, ouvre Réglages → « Supprimer mes données ». Ton compte est aussitôt supprimé du serveur, avec ton pseudo, tes points de ligue, tes résultats et tes récompenses. Les enregistrements d’achats sont conservés pour des obligations comptables et fiscales, mais sans aucun lien avec toi. Ta progression et tes pièces sur le téléphone ne sont pas touchées ; la prochaine fois que tu ouvriras le jeu, un nouveau compte avec un nouvel identifiant aléatoire sera créé. Si tu ne peux pas utiliser cette option, écris à {email} en indiquant ton pseudo dans le jeu et je supprimerai le compte.",
            ]),
            ("Tes choix", [
                "Si tu te trouves dans l’EEE, au Royaume-Uni ou en Suisse, le jeu te demande ton consentement au premier lancement. Tu peux modifier ta réponse à tout moment dans le jeu : Réglages → Choix de confidentialité des pubs.",
                "Sur iPhone et iPad, iOS te demande si le jeu peut te suivre. Tu peux modifier ce choix à tout moment dans les Réglages de l’appareil → Confidentialité et sécurité → Suivi. Tu peux aussi réinitialiser ton identifiant publicitaire dans les réglages de l’appareil.",
                "Acheter « Supprimer les pubs » arrête les publicités entre les niveaux. Les publicités récompensées, que tu choisis de regarder pour un indice ou du temps en plus, restent disponibles.",
            ]),
            ("Achats intégrés", [
                "Les achats se font sur l’App Store (iPhone et iPad) ou sur Google Play (Android) et sont traités par Apple ou Google ; je ne reçois jamais tes informations de paiement. Le jeu utilise Unity In-App Purchasing, de Unity Technologies, pour communiquer avec la boutique ; il vérifie tes achats sur ton appareil. À chaque achat, Unity reçoit aussi le produit, son prix et sa devise, le numéro de transaction, des identifiants de l’appareil (sur iOS, comme l’identifiant fournisseur et, si tu autorises le suivi, l’identifiant publicitaire) et des informations sur l’appareil comme le modèle, la version du système et la langue, qu’il utilise pour analyser les achats. Voir la {apple_privacy_link}, la {google_privacy_link} et la {unity_privacy_link}.",
            ]),
            ("Enfants", [
                "Le jeu ne s’adresse pas aux enfants de moins de 13 ans, et je ne collecte pas sciemment d’informations personnelles les concernant.",
            ]),
            ("Conservation et suppression", [
                "Supprimer le jeu supprime tout ce qu’il a enregistré sur ton appareil. Les informations collectées par Google sont conservées et supprimées selon la politique de Google ; les statistiques du jeu sont supprimées après 14 mois. Supprimer le jeu ne supprime pas ton compte sur le serveur du jeu ; voir « Supprimer tes données » plus haut.",
            ]),
            ("Modifications", [
                "Si cette politique change, la nouvelle version sera publiée sur cette page avec une nouvelle date.",
            ]),
            ("Contact", [
                "Questions sur la confidentialité : {email}",
            ]),
        ],
        "google_privacy": "Politique de confidentialité de Google",
        "apple_privacy": "Politique de confidentialité d’Apple",
        "unity_privacy": "Politique de confidentialité de Unity",
    },
}

STYLE = """
:root { --bg: #f7f4ee; --ink: #1f2430; --muted: #5c6370; --rule: #e2ddd3; --accent: #c2410c; --card: #ffffff; }
@media (prefers-color-scheme: dark) { :root { --bg: #15171c; --ink: #eceae5; --muted: #a3a8b3; --rule: #2a2e36; --accent: #fb923c; --card: #1c1f26; } }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 17px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
main { max-width: 720px; margin: 0 auto; padding: 32px 20px 64px; }
nav { display: flex; flex-wrap: wrap; gap: 6px 14px; font-size: 14px; margin-bottom: 28px; }
nav a, nav span { color: var(--muted); text-decoration: none; }
nav span { color: var(--ink); font-weight: 600; }
nav a:hover { color: var(--accent); }
.game { font-size: 14px; letter-spacing: .08em; text-transform: uppercase; color: var(--accent); font-weight: 700; margin: 0; }
h1 { font-size: 32px; line-height: 1.2; margin: 6px 0 4px; }
.date { color: var(--muted); font-size: 14px; margin: 0 0 24px; }
h2 { font-size: 19px; margin: 32px 0 8px; padding-top: 20px; border-top: 1px solid var(--rule); }
p { margin: 0 0 12px; }
ol { margin: 0 0 12px; padding-left: 26px; }
li { margin: 0 0 6px; }
a { color: var(--accent); overflow-wrap: anywhere; }
footer { margin-top: 40px; color: var(--muted); font-size: 14px; }
"""


def page(lang_attr, title, body):
    return f"""<!doctype html>
<html lang="{lang_attr}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>{STYLE}</style>
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""


def link(url, text=None):
    return f'<a href="{url}">{html.escape(text or url)}</a>'


def rich(text, fill):
    """A paragraph as HTML: escaped, its {links} filled in, **bold** as <strong>."""
    escaped = html.escape(text)
    for key, value in fill.items():
        escaped = escaped.replace("{" + key + "}", value)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)


def policy(code):
    t = P[code]
    fill = {
        "developer": html.escape(DEVELOPER),
        "email": link("mailto:" + EMAIL, EMAIL),
        "google_partners": link(GOOGLE_PARTNERS),
        "google_privacy_link": link(GOOGLE_PRIVACY, t["google_privacy"]),
        "apple_privacy_link": link(APPLE_PRIVACY, t["apple_privacy"]),
        "unity_privacy_link": link(UNITY_PRIVACY, t["unity_privacy"]),
    }
    depth = "../" if code != "en" else ""
    nav = " ".join(
        f"<span>{name}</span>" if c == code else f'<a href="{depth}{"" if c == "en" else c + "/"}" hreflang="{HTML_LANG[c]}">{name}</a>'
        for c, name in LANGS)
    parts = [f"<nav>{nav}</nav>", '<p class="game">Whose Bag?</p>', f"<h1>{html.escape(t['title'])}</h1>",
             f'<p class="date">{t["updated"]}: {UPDATED[code]}</p>', f"<p>{html.escape(t['intro']).replace(html.escape('{developer}'), fill['developer'])}</p>"]
    for heading, paragraphs in t["sections"]:
        parts.append(f"<h2>{html.escape(heading)}</h2>")
        for text in paragraphs:
            if isinstance(text, list):
                parts.append("<ol>" + "".join(f"<li>{rich(item, fill)}</li>" for item in text) + "</ol>")
            else:
                parts.append(f"<p>{rich(text, fill)}</p>")
    parts.append(f'<footer>© 2026 {html.escape(DEVELOPER)}</footer>')
    return page(HTML_LANG[code], f"{t['title']} · Whose Bag?", "\n".join(parts))


# The support page (the App Store's support URL): a short answer per language, then the contact.
SUPPORT = [
    ("en", "Help", "Whose Bag? has no account: your progress is saved on your device. Bought “Remove ads” on another device or after reinstalling? Open Settings → Restore purchases. For anything else, write to"),
    ("tr", "Yardım", "Whose Bag?’de hesap yoktur; ilerlemen cihazında saklanır. “Reklamları kaldır”ı başka bir cihazda ya da yeniden yüklemeden önce aldıysan Ayarlar → Satın almaları geri yükle’ye dokun. Diğer her şey için yaz:"),
    ("es", "Ayuda", "Whose Bag? no tiene cuentas: tu progreso se guarda en tu dispositivo. ¿Compraste “Quitar anuncios” en otro dispositivo o antes de reinstalar? Abre Ajustes → Restaurar compras. Para cualquier otra cosa, escribe a"),
    ("pt", "Ajuda", "Whose Bag? não tem contas: seu progresso fica salvo no seu dispositivo. Comprou “Remover anúncios” em outro aparelho ou antes de reinstalar? Abra Configurações → Restaurar compras. Para qualquer outra coisa, escreva para"),
    ("de", "Hilfe", "Whose Bag? hat keine Konten: Dein Fortschritt wird auf deinem Gerät gespeichert. „Werbung entfernen“ auf einem anderen Gerät oder vor einer Neuinstallation gekauft? Öffne Einstellungen → Käufe wiederherstellen. Für alles andere schreib an"),
    ("fr", "Aide", "Whose Bag? n’a pas de compte : ta progression est enregistrée sur ton appareil. Tu as acheté « Supprimer les pubs » sur un autre appareil ou avant de réinstaller ? Ouvre Réglages → Restaurer les achats. Pour tout le reste, écris à"),
]


def support():
    parts = ['<p class="game">Whose Bag?</p>', "<h1>Help · Yardım · Ayuda · Ajuda · Hilfe · Aide</h1>"]
    for code, heading, text in SUPPORT:
        policy = "privacy/" + ("" if code == "en" else code + "/")
        parts.append(f'<h2 lang="{HTML_LANG[code]}">{html.escape(heading)}</h2>')
        parts.append(f'<p lang="{HTML_LANG[code]}">{html.escape(text)} {link("mailto:" + EMAIL, EMAIL)}. {link(policy, P[code]["title"])}</p>')
    parts.append(f'<footer>© 2026 {html.escape(DEVELOPER)}</footer>')
    return page("en", "Whose Bag? · Help", "\n".join(parts))


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    for code, _ in LANGS:
        write(f"whose-bag/privacy/{'' if code == 'en' else code + '/'}index.html", policy(code))
    write("whose-bag/index.html", support())
    home = "\n".join([
        f"<h1>{html.escape(DEVELOPER)}</h1>",
        "<p>Independent mobile games.</p>",
        "<h2>Whose Bag?</h2>",
        "<p>Pack a passenger’s suitcase before the flight leaves, then guess whose bag it is.</p>",
        f'<p>{link("whose-bag/", "Help")} · {link("whose-bag/privacy/", "Privacy Policy")}</p>',
        f'<footer>{link("mailto:" + EMAIL, EMAIL)}</footer>',
    ])
    write("index.html", page("en", DEVELOPER, home))
    print("built: index.html, whose-bag/ (help) and whose-bag/privacy in", len(LANGS), "languages")


if __name__ == "__main__":
    main()
