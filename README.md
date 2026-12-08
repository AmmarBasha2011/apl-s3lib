# مكتبة s3lib للغة APL

مكتبة s3lib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `s3lib`.

## التثبيت

```
عمار مكتبة تحميل s3lib
```

أو من داخل مشروعك:

```apl
استورد s3lib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `s3lib`، فلازم تكون متسطبة:

```
pip install s3lib
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 45، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `س_3_ليب_S_3_بيت_تدفق` | `s3lib.S3ByteStream` | دالة |
| `س_3_ليب_S_3_بيت_تدفق_اقرأ` | `s3lib.S3ByteStream.read` | دالة |
| `س_3_ليب_بريكونديتيون_فيليد` | `s3lib.PreconditionFailed` | دالة |
| `س_3_ليب_بوت_نتيجة` | `s3lib.PutResult` | دالة |
| `س_3_ليب_بول_كونيكتيون_بول` | `s3lib.pool.ConnectionPool` | دالة |
| `س_3_ليب_بول_كونيكتيون_بول_أغلق` | `s3lib.pool.ConnectionPool.close` | دالة |
| `س_3_ليب_بول_كونيكتيون_بول_إحصاءات` | `s3lib.pool.ConnectionPool.stats` | دالة |
| `س_3_ليب_بول_كونيكتيون_بول_ليس` | `s3lib.pool.ConnectionPool.lease` | دالة |
| `س_3_ليب_بول_كونيكتيون_ليس` | `s3lib.pool.ConnectionLease` | دالة |
| `س_3_ليب_سيجف_4_إنشاء_كانونيكال_ريكويست` | `s3lib.sigv4.create_canonical_request` | دالة |
| `س_3_ليب_سيجف_4_إنشاء_نص_إلى_سيجن` | `s3lib.sigv4.create_string_to_sign` | دالة |
| `س_3_ليب_سيجف_4_جلب_تاريخ` | `s3lib.sigv4.get_date` | دالة |
| `س_3_ليب_سيجف_4_جلب_تيميستامب` | `s3lib.sigv4.get_timestamp` | دالة |
| `س_3_ليب_سيجف_4_ديريف_سيجنينج_مفتاح` | `s3lib.sigv4.derive_signing_key` | دالة |
| `س_3_ليب_سيجف_4_سيجن_ريكويست_ف_4` | `s3lib.sigv4.sign_request_v4` | دالة |
| `س_3_ليب_سيجف_4_كالكولات_سيجناتور` | `s3lib.sigv4.calculate_signature` | دالة |
| `س_3_ليب_سيجف_4_هاش_بيلود` | `s3lib.sigv4.hash_payload` | دالة |
| `س_3_ليب_سيجن` | `s3lib.sign` | دالة |
| `س_3_ليب_سيجن_كونتينت` | `s3lib.sign_content` | دالة |
| `س_3_ليب_سيجن_كونتينت_يف_بوسيبل` | `s3lib.sign_content_if_possible` | دالة |
| `س_3_ليب_شا_256_هيكس_إلى_أساس_64` | `s3lib.sha256_hex_to_base64` | دالة |
| `س_3_ليب_كالكولات_تشيكسوم` | `s3lib.calculate_checksum` | دالة |
| `س_3_ليب_كالكولات_تشيكسوم_يف_بوسيبل` | `s3lib.calculate_checksum_if_possible` | دالة |
| `س_3_ليب_كونيكتيون` | `s3lib.Connection` | دالة |
| `س_3_ليب_كونيكتيون_إحصاءات` | `s3lib.Connection.stats` | دالة |
| `س_3_ليب_كونيكتيون_احذف_وبجيكت` | `s3lib.Connection.delete_object` | دالة |
| `س_3_ليب_كونيكتيون_احذف_وبجيكتس` | `s3lib.Connection.delete_objects` | دالة |
| `س_3_ليب_كونيكتيون_انسخ_وبجيكت` | `s3lib.Connection.copy_object` | دالة |
| `س_3_ليب_كونيكتيون_بوت_وبجيكت` | `s3lib.Connection.put_object` | دالة |
| `س_3_ليب_كونيكتيون_بوت_وبجيكت_2` | `s3lib.Connection.put_object2` | دالة |
| `س_3_ليب_كونيكتيون_جلب_وبجيكت` | `s3lib.Connection.get_object` | دالة |
| `س_3_ليب_كونيكتيون_جلب_وبجيكت_2` | `s3lib.Connection.get_object2` | دالة |
| `س_3_ليب_كونيكتيون_جلب_وبجيكت_ورل` | `s3lib.Connection.get_object_url` | دالة |
| `س_3_ليب_كونيكتيون_رأس_وبجيكت` | `s3lib.Connection.head_object` | دالة |
| `س_3_ليب_كونيكتيون_قائمة_بوكيت` | `s3lib.Connection.list_bucket` | دالة |
| `س_3_ليب_كونيكتيون_قائمة_بوكيت_2` | `s3lib.Connection.list_bucket2` | دالة |
| `س_3_ليب_كونيكتيون_قائمة_بوكيتس` | `s3lib.Connection.list_buckets` | دالة |
| `س_3_ليب_كونيكتيون_ليفيسيكل_خطأ` | `s3lib.ConnectionLifecycleError` | دالة |
| `س_3_ليب_كونيكتيون_هل_ريدي` | `s3lib.Connection.is_ready` | دالة |
| `س_3_ليب_وتيلس_باتشيفي` | `s3lib.utils.batchify` | دالة |
| `س_3_ليب_وتيلس_جلب_نص_إلى_سيجن` | `s3lib.utils.get_string_to_sign` | دالة |
| `س_3_ليب_وتيلس_خذ` | `s3lib.utils.take` | دالة |
| `س_3_ليب_وتيلس_ريس_هتب_ريسب_خطأ` | `s3lib.utils.raise_http_resp_error` | دالة |
| `س_3_ليب_وتيلس_قسّم_ارجس` | `s3lib.utils.split_args` | دالة |
| `س_3_ليب_وتيلس_قسّم_هيديرس` | `s3lib.utils.split_headers` | دالة |
| `س_3_ليب_API_فيرسيون` | `s3lib.API_VERSION` | ثابت |
| `س_3_ليب_DEBUG` | `s3lib.DEBUG` | ثابت |
| `س_3_ليب_KEY_PATH` | `s3lib.KEY_PATH` | ثابت |
| `س_3_ليب_LIST_بوكيت_KEY` | `s3lib.LIST_BUCKET_KEY` | ثابت |
| `س_3_ليب_NO_كونتينت` | `s3lib.NO_CONTENT` | ثابت |
| `س_3_ليب_OK` | `s3lib.OK` | ثابت |
| `س_3_ليب_ST_SIZE` | `s3lib.ST_SIZE` | ثابت |
