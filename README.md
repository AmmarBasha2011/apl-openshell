# مكتبة openshell للغة APL

مكتبة openshell للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `openshell`.

## التثبيت

```
عمار مكتبة تحميل openshell
```

أو من داخل مشروعك:

```apl
استورد openshell
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `openshell`، فلازم تكون متسطبة:

```
pip install openshell
```

## الكلمات اللي بتضيفها

**92 عنصراً عربياً** (الدوال: 84، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبينشيل_بروفيديرس_بروفيدير_كريدينتيال_قيمة` | `openshell.providers.ProviderCredentialValue` | دالة |
| `وبينشيل_بروفيديرس_بروفيدير_كلينت` | `openshell.providers.ProviderClient` | دالة |
| `وبينشيل_بروفيديرس_بروفيدير_كلينت_جلب_كريدينتيالس` | `openshell.providers.ProviderClient.get_credentials` | دالة |
| `وبينشيل_بروفيديرس_بروفيدير_كلينت_فروم_ساندبوكس_كلينت` | `openshell.providers.ProviderClient.from_sandbox_client` | دالة |
| `وبينشيل_ساندبوكس_باج` | `openshell.sandbox.Page` | دالة |
| `وبينشيل_ساندبوكس_باجير` | `openshell.sandbox.Pager` | دالة |
| `وبينشيل_ساندبوكس_باجير_كل` | `openshell.sandbox.Pager.all` | دالة |
| `وبينشيل_ساندبوكس_تلس_إعداد` | `openshell.sandbox.TlsConfig` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس` | `openshell.sandbox.Sandbox` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت` | `openshell.sandbox.SandboxTemplateClient` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_إنشاء` | `openshell.sandbox.SandboxTemplateClient.create` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_احذف` | `openshell.sandbox.SandboxTemplateClient.delete` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_جلب` | `openshell.sandbox.SandboxTemplateClient.get` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_فروم_ساندبوكس_كلينت` | `openshell.sandbox.SandboxTemplateClient.from_sandbox_client` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_قائمة` | `openshell.sandbox.SandboxTemplateClient.list` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_قائمة_فور_كل_وركسباسيس` | `openshell.sandbox.SandboxTemplateClient.list_for_all_workspaces` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_قائمة_كل` | `openshell.sandbox.SandboxTemplateClient.list_all` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_تيمبلات_كلينت_قائمة_كل_فور_كل_وركسباسيس` | `openshell.sandbox.SandboxTemplateClient.list_all_for_all_workspaces` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_خطأ` | `openshell.sandbox.SandboxError` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_ريف` | `openshell.sandbox.SandboxRef` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_ستاتوس_ريف` | `openshell.sandbox.SandboxStatusRef` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_سيسيون` | `openshell.sandbox.SandboxSession` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_سيسيون_إيقاف` | `openshell.sandbox.SandboxSession.stop` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_سيسيون_احذف` | `openshell.sandbox.SandboxSession.delete` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_سيسيون_بدء` | `openshell.sandbox.SandboxSession.start` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_سيسيون_ريسوم` | `openshell.sandbox.SandboxSession.resume` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_سيسيون_سوسبيند` | `openshell.sandbox.SandboxSession.suspend` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_سيسيون_يكسيك` | `openshell.sandbox.SandboxSession.exec` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_سيسيون_يكسيك_بيثون` | `openshell.sandbox.SandboxSession.exec_python` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_شرط_ريف` | `openshell.sandbox.SandboxConditionRef` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت` | `openshell.sandbox.SandboxClient` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_أغلق` | `openshell.sandbox.SandboxClient.close` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_إنشاء` | `openshell.sandbox.SandboxClient.create` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_إنشاء_سيسيون` | `openshell.sandbox.SandboxClient.create_session` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_إنشاء_سيسيون_فروم_تيمبلات` | `openshell.sandbox.SandboxClient.create_session_from_template` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_إنشاء_فروم_تيمبلات` | `openshell.sandbox.SandboxClient.create_from_template` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_إيقاف` | `openshell.sandbox.SandboxClient.stop` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_احذف` | `openshell.sandbox.SandboxClient.delete` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_انتظار_ديليتيد` | `openshell.sandbox.SandboxClient.wait_deleted` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_انتظار_ريدي` | `openshell.sandbox.SandboxClient.wait_ready` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_انتظار_ستوبيد` | `openshell.sandbox.SandboxClient.wait_stopped` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_انتظار_سوسبينديد` | `openshell.sandbox.SandboxClient.wait_suspended` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_بدء` | `openshell.sandbox.SandboxClient.start` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_بروفيديرس` | `openshell.sandbox.SandboxClient.providers` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_جلب` | `openshell.sandbox.SandboxClient.get` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_جلب_سيسيون` | `openshell.sandbox.SandboxClient.get_session` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_ريسوم` | `openshell.sandbox.SandboxClient.resume` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_ساندبوكس_تيمبلاتيس` | `openshell.sandbox.SandboxClient.sandbox_templates` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_سوسبيند` | `openshell.sandbox.SandboxClient.suspend` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_فروم_اكتيف_كلوستير` | `openshell.sandbox.SandboxClient.from_active_cluster` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة` | `openshell.sandbox.SandboxClient.list` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة_فور_كل_وركسباسيس` | `openshell.sandbox.SandboxClient.list_for_all_workspaces` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة_كل` | `openshell.sandbox.SandboxClient.list_all` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة_كل_فور_كل_وركسباسيس` | `openshell.sandbox.SandboxClient.list_all_for_all_workspaces` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة_يدس` | `openshell.sandbox.SandboxClient.list_ids` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_قائمة_يدس_فور_كل_وركسباسيس` | `openshell.sandbox.SandboxClient.list_ids_for_all_workspaces` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_هيلث` | `openshell.sandbox.SandboxClient.health` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_يكسيك` | `openshell.sandbox.SandboxClient.exec` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_يكسيك_بيثون` | `openshell.sandbox.SandboxClient.exec_python` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_كلينت_يكسيك_تدفق` | `openshell.sandbox.SandboxClient.exec_stream` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_وركلود_تيمبلات_بروفينانك_ريف` | `openshell.sandbox.SandboxWorkloadTemplateProvenanceRef` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_يكسيك` | `openshell.sandbox.Sandbox.exec` | دالة |
| `وبينشيل_ساندبوكس_ساندبوكس_يكسيك_بيثون` | `openshell.sandbox.Sandbox.exec_python` | دالة |
| `وبينشيل_ساندبوكس_سيرفيك_اوثوريزاتيون_نمط` | `openshell.sandbox.ServiceAuthorizationMode` | دالة |
| `وبينشيل_ساندبوكس_سيرفيك_يكسبوسور` | `openshell.sandbox.ServiceExposure` | دالة |
| `وبينشيل_ساندبوكس_كلينت_كريدينتيالس_اوث` | `openshell.sandbox.ClientCredentialsAuth` | دالة |
| `وبينشيل_ساندبوكس_وركسباك_ريف` | `openshell.sandbox.WorkspaceRef` | دالة |
| `وبينشيل_ساندبوكس_وركسباك_كلينت` | `openshell.sandbox.WorkspaceClient` | دالة |
| `وبينشيل_ساندبوكس_وركسباك_كلينت_إنشاء` | `openshell.sandbox.WorkspaceClient.create` | دالة |
| `وبينشيل_ساندبوكس_وركسباك_كلينت_احذف` | `openshell.sandbox.WorkspaceClient.delete` | دالة |
| `وبينشيل_ساندبوكس_وركسباك_كلينت_جلب` | `openshell.sandbox.WorkspaceClient.get` | دالة |
| `وبينشيل_ساندبوكس_وركسباك_كلينت_فروم_ساندبوكس_كلينت` | `openshell.sandbox.WorkspaceClient.from_sandbox_client` | دالة |
| `وبينشيل_ساندبوكس_وركسباك_كلينت_قائمة` | `openshell.sandbox.WorkspaceClient.list` | دالة |
| `وبينشيل_ساندبوكس_وركسباك_كلينت_قائمة_كل` | `openshell.sandbox.WorkspaceClient.list_all` | دالة |
| `وبينشيل_ساندبوكس_يكسيك_مقطع` | `openshell.sandbox.ExecChunk` | دالة |
| `وبينشيل_ساندبوكس_يكسيك_نتيجة` | `openshell.sandbox.ExecResult` | دالة |
| `وبينشيل_موتاتيونس_ديليتيون_اوتكوم` | `openshell.mutations.DeletionOutcome` | دالة |
| `وبينشيل_موتاتيونس_ديليتيون_نتيجة` | `openshell.mutations.DeletionResult` | دالة |
| `وبينشيل_يرورس_جاتيوي_خطأ` | `openshell.errors.GatewayError` | دالة |
| `وبينشيل_يرورس_جاتيوي_خطأ_ديتيلس` | `openshell.errors.GatewayError.details` | دالة |
| `وبينشيل_يرورس_جاتيوي_خطأ_كود` | `openshell.errors.GatewayError.code` | دالة |
| `وبينشيل_يرورس_خطأ_معلومات` | `openshell.errors.ErrorInfo` | دالة |
| `وبينشيل_يرورس_فروم_جربك_خطأ` | `openshell.errors.from_grpc_error` | دالة |
| `وبينشيل_يرورس_فيلد_فيولاتيون` | `openshell.errors.FieldViolation` | دالة |
| `وبينشيل_بروفيديرس_TYPE_تشيكينج` | `openshell.providers.TYPE_CHECKING` | ثابت |
| `وبينشيل_ساندبوكس_TYPE_تشيكينج` | `openshell.sandbox.TYPE_CHECKING` | ثابت |
| `وبينشيل_ساندبوكس_سيرفيك_اوثوريزاتيون_نمط_STRIP` | `openshell.sandbox.ServiceAuthorizationMode.STRIP` | ثابت |
| `وبينشيل_ساندبوكس_سيرفيك_اوثوريزاتيون_نمط_بيرير_باسثراوغ` | `openshell.sandbox.ServiceAuthorizationMode.BEARER_PASSTHROUGH` | ثابت |
| `وبينشيل_موتاتيونس_ديليتيون_اوتكوم_اكسيبتيد` | `openshell.mutations.DeletionOutcome.ACCEPTED` | ثابت |
| `وبينشيل_موتاتيونس_ديليتيون_اوتكوم_الريدي_ابسينت` | `openshell.mutations.DeletionOutcome.ALREADY_ABSENT` | ثابت |
| `وبينشيل_موتاتيونس_ديليتيون_اوتكوم_كومبليتيد` | `openshell.mutations.DeletionOutcome.COMPLETED` | ثابت |
| `وبينشيل_موتاتيونس_ديليتيون_اوتكوم_ونسبيسيفيد` | `openshell.mutations.DeletionOutcome.UNSPECIFIED` | ثابت |
