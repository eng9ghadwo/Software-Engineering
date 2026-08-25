# منصة صدى الصوتية — Django + PostgreSQL + VS Code

هذه الحزمة مشروع Django مستقل ويمكن فتحه وتشغيله مباشرة في **Visual Studio Code**. تحتوي على واجهة عربية، حسابات المستخدمين والملف الشخصي، لوحة إدارة، تصنيفات وبودكاستات وحلقات، وعلاقات **واحد-إلى-واحد** و**كثير-إلى-كثير**، ونماذج تحقق، وبيانات أولية، واختبارات.

> افتحي **مجلد `django_sada` نفسه** في VS Code، وليس المجلد الأب الذي يحتوي على المشروعين.

## المتطلبات المسبقة

| الأداة | الإصدار المقترح | الاستخدام |
|---|---:|---|
| [Python](https://www.python.org/downloads/) | 3.11 أو أحدث | تشغيل Django والبيئة الافتراضية |
| [PostgreSQL](https://www.postgresql.org/download/) | 15 أو أحدث | قاعدة بيانات المشروع |
| [VS Code](https://code.visualstudio.com/) | أحدث إصدار | فتح المشروع والتصحيح |
| إضافة Python لـ VS Code | أحدث إصدار | اختيار المفسر وتشغيل الأوامر |

## الخطوة 1: فتح المشروع في VS Code

فكي ضغط الملف، ثم من VS Code اختاري **File → Open Folder** وحددي مجلد `django_sada`. سيجد VS Code تلقائيًا ملفات `.vscode` التي أُعدّت للتشغيل والـ migrations والاختبارات.

## الخطوة 2: إنشاء البيئة الافتراضية وتثبيت المتطلبات

### Windows

افتحي Terminal داخل VS Code واكتبي:

```bat
setup_windows.bat
```

أو نفذيها يدويًا:

```bat
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
copy environment.template .env
```

### macOS أو Linux

```bash
chmod +x setup_mac_linux.sh
./setup_mac_linux.sh
```

أو نفذيها يدويًا:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp environment.template .env
```

بعد الإنشاء، اضغطي `Ctrl+Shift+P` في VS Code ثم اختاري **Python: Select Interpreter** واختاري المفسر الموجود في `.venv`.

## الخطوة 3: إعداد PostgreSQL

ثبتي PostgreSQL وشغّلي خدمة الخادم. افتحي أداة **SQL Shell (psql)** أو Terminal ثم سجّلي الدخول بالمستخدم `postgres`.

```bash
psql -U postgres
```

نفذي الأوامر التالية، مع استبدال كلمة المرور بقيمة قوية خاصة بك:

```sql
CREATE USER sada_user WITH PASSWORD 'ضع_كلمة_مرور_قوية_هنا';
CREATE DATABASE sada_db OWNER sada_user;
GRANT ALL PRIVILEGES ON DATABASE sada_db TO sada_user;
\q
```

بعد ذلك افتحي ملف `.env` الذي أنشأته في الخطوة السابقة، وعدّلي سطر `DATABASE_URL` ليطابق كلمة المرور التي اخترتها:

```text
DATABASE_URL=postgresql://sada_user:ضع_كلمة_مرور_قوية_هنا@127.0.0.1:5432/sada_db
```

> إذا تضمنت كلمة المرور رموزًا مثل `@` أو `:` أو `/`، استخدمي كلمة مرور بلا هذه الرموز في البداية أو شفّريها بصيغة URL encoding، لأن رابط قاعدة البيانات يتطلب ذلك.

## الخطوة 4: تجهيز الجداول والمحتوى الأولي

من Terminal داخل VS Code، وتأكدّي أن `(.venv)` ظاهر في بداية السطر، شغّلي:

```bash
python manage.py migrate
python manage.py seed_sada
python manage.py createsuperuser
```

أمر `seed_sada` يضيف تصنيفات وبودكاستات وحلقات أولية لمنصة صدى. أما `createsuperuser` فينشئ حسابًا شخصيًا لإدارة المحتوى من لوحة Django.

## الخطوة 5: تشغيل الموقع

```bash
python manage.py runserver
```

ثم افتحي الروابط التالية:

| الرابط | الوظيفة |
|---|---|
| `http://127.0.0.1:8000/` | واجهة صدى العامة |
| `http://127.0.0.1:8000/account/register/` | إنشاء حساب |
| `http://127.0.0.1:8000/account/login/` | تسجيل الدخول |
| `http://127.0.0.1:8000/admin/` | لوحة إدارة Django |
| `http://127.0.0.1:8000/studio/` | استوديو إدارة المحتوى للمستخدمين ذوي صلاحية الموظف |

وللتصحيح من VS Code: افتحي تبويب **Run and Debug** ثم اختاري **Django: تشغيل صدى** واضغطي `F5`.

## الاختبارات

```bash
python manage.py test
```

تغطي الاختبارات علاقة المستخدم بالملف الشخصي، وعلاقات التصنيفات، وForms، ودوال QuerySet، وتحميل الصفحة الرئيسية.

## عند ظهور مشكلة

| المشكلة | الحل السريع |
|---|---|
| `ModuleNotFoundError` | تأكدي من تفعيل `.venv` ثم شغّلي `pip install -r requirements.txt`. |
| `password authentication failed` | راجعي اسم المستخدم وكلمة المرور في `.env` و`DATABASE_URL`. |
| `connection refused` | تأكدي أن خدمة PostgreSQL تعمل وأن المنفذ هو `5432`. |
| `relation does not exist` | نفذي `python manage.py migrate` من جديد. |
| المنفذ 8000 مستخدم | شغلي `python manage.py runserver 8001` ثم افتحي `http://127.0.0.1:8001/`. |

## ملاحظات مهمة

لا ترفعي ملف `.env` أو مجلد `.venv` إلى GitHub. يحتوي ملف `environment.template` على قالب آمن فقط، بينما يبقى ملف `.env` محليًا على جهازك.
