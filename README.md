<div align="center">

<img src=".github/banner.png" alt="WepodPy" width="100%" />

<br/><br/>

<b>کلاینت async و پرسرعت پایتون برای API اپلیکیشن ویپاد</b>
<br/>
<sub>دیجیتال‌بانک پاسارگاد (داتین)، به‌صورت کتابخانه‌ی پایتونی</sub>

<br/><br/>

<img src="https://img.shields.io/badge/python-3.9%2B-blue?logo=python&logoColor=white" alt="python"/>
<img src="https://img.shields.io/badge/built%20with-httpx-7B4FFF" alt="httpx"/>
<img src="https://img.shields.io/badge/async-await-00A98F" alt="async"/>
<img src="https://img.shields.io/badge/License-MIT-green.svg" alt="license"/>
<img src="https://img.shields.io/badge/endpoints-260-orange" alt="endpoints"/>

</div>

<hr/>

<blockquote>
سلب مسئولیت: این یک کتابخانهٔ غیررسمی است که از طریق مهندسی معکوس اپلیکیشن رسمی ویپاد
(نسخهٔ 5.1.3، بستهٔ com.dotin.wepod) ساخته شده و هیچ وابستگی‌ای به بانک پاسارگاد یا شرکت
داتین/فناپ ندارد. فقط برای اهداف قانونی مانند پژوهش، آموزش، تست امنیت و هم‌کنش‌پذیری استفاده
کنید. مسئولیت استفاده با خودتان است.
</blockquote>

<br/>

<h2>ویژگی‌ها</h2>

<ul>
<li>کاملاً async و پرسرعت، بر پایهٔ httpx.AsyncClient با HTTP/2، connection pooling و اجرای موازی.</li>
<li>پوشش ۲۶۰ اندپوینت در ۴۲ فضای‌نام: بانکی (وام، کیف‌پول، کارت دیجیتال، سپرده، شاپرک، انتقال هوشمند، چک، شبا و غیره) و oauth2 و باشگاه مشتریان.</li>
<li>جریان ورود oauth2 آماده: validateUsername، authorize، verify و مدیریت خودکار توکن.</li>
<li>retry و backoff خودکار روی خطاهای شبکه، ۵xx و محدودیت نرخ (۴۲۹).</li>
<li>تست‌شده با pytest و respx.</li>
<li>بدون وابستگی سنگین، فقط httpx.</li>
</ul>

<br/>

<h2>نصب</h2>

<b>نصب مستقیم از گیت‌هاب (پیشنهادی):</b>

```bash
pip install "git+https://github.com/Ho3einX/Wepod.git"
```

<b>نصب برای توسعه:</b>

```bash
git clone https://github.com/Ho3einX/Wepod.git
cd Wepod
pip install -e ".[dev]"
```

<br/>

<h2>شروع سریع</h2>

```python
import asyncio
from wepod import WepodClient

async def main():
    async with WepodClient(base_url="https://api.wepod.ir/") as z:
        await z.validate_username("09120000000")
        await z.authorize("09120000000")
        await z.verify("1234", username="09120000000")
        print(await z.landing.get_user_init_info())

asyncio.run(main())
```

<br/>

<h2>آموزش گام‌به‌گام</h2>

<h3>۱) ساخت کلاینت</h3>

آدرس API اصلی ویپاد به‌صورت زیردامنهٔ قابل‌پیکربندی ساخته می‌شود و در اپ هاردکد نیست؛
بنابراین base_url را خودتان تعیین کنید.

```python
from wepod import WepodClient, DeviceInfo

z = WepodClient(
    base_url="https://api.wepod.ir/",
    language="fa",
    http2=True,
    max_retries=2,
    timeout=30.0,
    device=DeviceInfo(device_name="MyApp"),
)
```

<h3>۲) ورود (oauth2)</h3>

```python
await z.validate_username("09120000000")
await z.authorize("09120000000")
await z.verify("1234", username="09120000000")
```

اگر توکن دارید:

```python
z.set_access_token("eyJ...", refresh="...")
await z.refresh()
```

<h3>۳) فراخوانی اندپوینت‌ها</h3>

هر فضای‌نام یک کنترلر است و هر اندپوینت یک متد async با نام snake_case:

```python
await z.wallet.get_account_credit()
await z.loan.get_contracts()
await z.digital_card.get_cards()
await z.deposit.get_deposits()
await z.smart_transfer.detect_input_type(json={"input": "..."})
await z.oauth_user.update_profile(json={...})
```

<h3>۴) اجرای موازی</h3>

```python
credit, cards, loans = await z.gather(
    z.wallet.get_account_credit(),
    z.digital_card.get_cards(),
    z.loan.get_contracts(),
)
```

<h3>۵) فراخوانی مسیر دلخواه</h3>

```python
await z.call("POST", "/api/SomeController/someAction", json={...})
```

<h3>۶) مدیریت خطا</h3>

```python
from wepod import WepodAuthError, WepodAPIError, WepodRateLimitError

try:
    await z.wallet.get_account_credit()
except WepodAuthError:
    await z.refresh()
except WepodRateLimitError as e:
    print("rate limit", e.status)
except WepodAPIError as e:
    print("server error", e.status, e.message)
```

<br/>

<h2>فضاهای‌نام (کنترلرها)</h2>

<table>
<tr><th>فضای‌نام</th><th>کاربرد</th></tr>
<tr><td>z.loan</td><td>وام، قرارداد، اقساط</td></tr>
<tr><td>z.wallet</td><td>کیف‌پول و موجودی</td></tr>
<tr><td>z.digital_card</td><td>کارت دیجیتال</td></tr>
<tr><td>z.debit_card / z.cyber_card</td><td>کارت نقدی و گیفت‌کارت سایبری</td></tr>
<tr><td>z.deposit / z.sheba</td><td>سپرده و شبا</td></tr>
<tr><td>z.shaparak</td><td>درگاه و پرداخت</td></tr>
<tr><td>z.smart_transfer</td><td>انتقال هوشمند</td></tr>
<tr><td>z.cheque</td><td>چک</td></tr>
<tr><td>z.gift_card</td><td>کارت هدیه</td></tr>
<tr><td>z.oauth_user / z.oauth_auth / z.oauth_token</td><td>پروفایل، احراز هویت، توکن</td></tr>
<tr><td>z.club_*</td><td>باشگاه مشتریان، کد تخفیف، تیکتینگ</td></tr>
</table>

فهرست کامل متدها و مسیرها در پوشهٔ docs قرار دارد.

<br/>

<h2>رمزنگاری، توضیح کامل</h2>

برخلاف برخی اپ‌های مشابه، ویپاد لایهٔ رمزنگاری سفارشی با کلید ضعیف ندارد و بر استانداردها
تکیه می‌کند.

<h3>لایهٔ انتقال (TLS)</h3>

تمام ترافیک روی HTTPS/TLS است. در مانیفست اپ، ترافیک cleartext صریحاً غیرفعال شده
(usesCleartextTraffic=false) و یک networkSecurityConfig تعریف شده است.

<h3>رمزنگاری نامتقارن (RSA)</h3>

برای تبادل کلید و امضا از RSA با حالت‌های امن استفاده شده است:
RSA/ECB/OAEPWithSHA (توصیه‌شده)، RSA/None/OAEPWithSHA، RSA/ECB/PKCS1Padding و امضای RSA/PSS.

<h3>رمزنگاری متقارن (AES)</h3>

AES/GCM/NoPadding که یک حالت احراز اصالت‌دار و امروزی است، در کنار AES/CBC/PKCS7Padding.
الگوریتم‌های قدیمی مانند DES/DESede فقط در کتابخانه‌های جانبی دیده می‌شوند و در منطق اصلی به کار نمی‌روند.

<h3>اشتقاق کلید و یکپارچگی (KDF و MAC)</h3>

برای اشتقاق کلید از رمز عبور از PBKDF2WithHmacSHA1 و برای صحت پیام از خانوادهٔ
HmacSHA256/384/512 استفاده شده است.

<h3>ذخیرهٔ امن سمت دستگاه</h3>

کلیدها و مقادیر حساس در AndroidKeyStore و با MasterKey (androidx.security.crypto) نگهداری
می‌شوند. اپ از احراز هویت بیومتریک هم پشتیبانی می‌کند (مجوزهای USE_BIOMETRIC و USE_FINGERPRINT)
و اندپوینت‌های registerBiometric و refreshByBiometric برای ورود با اثر انگشت دارد.

<h3>جمع‌بندی امنیتی</h3>

پروفایل رمزنگاری ویپاد استاندارد و به‌روز است (AES-GCM، RSA-OAEP/PSS، PBKDF2، Keystore،
بیومتریک) و امنیت واقعی ارتباط بر پایهٔ TLS و این استانداردهاست.

<br/>

<h2>تست</h2>

```bash
pip install -e ".[dev]"
pytest -q
```

<h2>مجوز</h2>

این پروژه تحت مجوز MIT منتشر شده است.

<div align="center">
<sub>ساخته‌شده برای جامعهٔ توسعه‌دهندگان ایرانی</sub>
</div>
