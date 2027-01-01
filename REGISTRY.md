# فهرست مخزن‌های اسکیل

این فهرست از 2026-12-27 نگه‌داری می‌شود. هر ۶ ساعت X برای اسکیل‌های جدید جستجو می‌شود و هر مخزن گیت‌هابی که پیدا شود، با وضعیتش، اینجا ثبت می‌شود تا وقتی لازم شد نصب شود.

وضعیت‌ها: `installed` نصب‌شده، `candidate` نامزد بررسی‌نشده یا در انتظار نیاز، `rejected` ردشده به دلیل امنیتی یا تکراری بودن، `catalog` کاتالوگ بزرگ که یکجا نصب نمی‌شود.

## قواعد امنیتی نصب خودکار

کاربر در 2026-12-27 اجازه داد اسکیل‌های خوب به‌صورت خودکار نصب شوند و هشدار داد بعضی اسکیل‌ها مثل ویروس ساخته شده‌اند. نصب خودکار فقط وقتی مجاز است که همه‌ی این شرط‌ها برقرار باشد:

- اسکیل برای کارهای واقعی کاربر مفید باشد: گیت‌هاب و GitHub Actions، Cloudflare، Go و کالکتور کانفیگ، اتوماسیون و زمان‌بندی، سایت و SEO، ویدیو و محتوای فارسی، تحقیق و خواندن X و وب، سه‌بعدی و Space.
- متن کامل SKILL.md و هر اسکریپتی که اجرا می‌کند خوانده شده باشد.
- هیچ دستور پنهان‌کاری از کاربر، نادیده گرفتن دستورهای قبلی، ارسال داده به بیرون، دسترسی به کوکی و نشست و رمز و کلید، دانلود و اجرای کد بیشتر، نصب‌کننده‌ی لوله‌ای به شل، حذف فایل، یا نیاز به حساب و پرداخت نداشته باشد.
- مجوزش روشن باشد و با اسکیل موجود تکراری نباشد.
- نسخه‌ی سازگارشده در `~/workspace/custom-skills/` نصب شود، نه اجرای نصب‌کننده‌ی خودش.

هر چیزی که یکی از این شرط‌ها را نداشته باشد نصب نمی‌شود؛ با دلیلش در بخش ردشده یا نامزدها ثبت می‌شود تا کاربر خودش تصمیم بگیرد.

## نصب‌شده‌ها

| مخزن | اسکیل نصب‌شده | منبع | تاریخ |
|---|---|---|---|
| https://github.com/shuo4476-ship-it/muse-active-learning | muse_active_learning | پست DavidChina2027 و AylaHusnah در X | 2026-12-27 |
| https://github.com/larashero3-dotcom/lieflat-less-ai-tone | lieflat_less_ai_tone | پست DavidChina2027 و AylaHusnah در X | 2026-12-27 |
| https://github.com/Jonnyhlkw/muse-xkit | muse_xkit | پست DavidChina2027 و AylaHusnah در X | 2026-12-27 |
| https://github.com/vercel-labs/skills | find_skills | پست DavidChina2027 و AylaHusnah در X | 2026-12-27 |
| https://github.com/masonmosen/muse-video-prompt-skill | muse_video_prompt | پست DavidChina2027 و AylaHusnah در X | 2026-12-27 |
| https://github.com/Panniantong/Agent-Reach | agent_reach | پست DavidChina2027 در X | 2026-12-27 |
| https://github.com/remotion-dev/skills | remotion_best_practices | پست DavidChina2027 و AylaHusnah در X | 2026-12-27 |
| https://github.com/aicodedecode/awesome-muse-skills | awesome_muse_skills و شش اسکیل منتخب کاتالوگ؛ خود کاتالوگ هزاران اسکیل دارد و تک‌تک و هنگام نیاز بررسی و نصب می‌شود، نه یکجا؛ بخشی نصب‌شده و بخشی فقط در گیت‌هاب ذخیره شده است | پست ai_ba_reza در X | 2026-12-27 |
| https://github.com/cloudflare/skills | cloudflare_wrangler، cloudflare_workers_best_practices، web_perf_audit (زیرمجموعه‌ی رسمی، Apache-2.0، کامیت 632f781؛ بدون MCP و بدون جریان ارسال بازخورد) | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/eduardo-sl/go-agent-skills | go_dependency_audit و go_security_audit (از ۳۵ اسکیل Go، MIT، کامیت e25b517؛ بقیه با go_pro هم‌پوشانی دارند و نصب نشدند) | پست AtharvMixraw در X | 2026-12-28 |
| https://github.com/0xaasis/rinse-my-skill | rinse_my_skill (اسکنر ایستای امنیت اسکیل، MIT، کامیت c656a86؛ اسکریپت کامل خوانده شد: فقط کتابخانه‌ی استاندارد پایتون، بدون شبکه و اجرای کد اسکیل اسکن‌شده؛ نسخه‌ی سازگارشده فقط گزارش می‌دهد و --clean بدون درخواست صریح کاربر استفاده نمی‌شود؛ امتیاز تمیز جای خواندن کامل را نمی‌گیرد) | پست DadWhoBuilds در X | 2026-12-31 |

| https://github.com/ramin00542/muse-skills/tree/main/muse-built/no-heavy-files | no_heavy_files (قانون «هر فایل سنگین نباشد»: فایل کد بزرگ ساخته نشود، صفحه و ماژول به فایل‌های کوچک هم‌مسئولیت شکسته شود، پیش از افزودن قابلیت اندازه فایل بررسی شود، بالای حدود ۵۰۰ خط برای شکستن برنامه‌ریزی شود و هنگام تحویل تعداد خط فایل‌های بزرگ گزارش شود؛ متن در muse-built/no-heavy-files) | دستور مستقیم کاربر | 2026-12-31 |

| https://github.com/ramin00542/muse-skills/tree/main/muse-built/professional-android-craft | professional_android_craft (قانون‌های برنامه‌نویس حرفه‌ای با تأیید کاربر: طراحی قبل از کد و نوشتن تصمیم و مهاجرت و حالت مرزی؛ معماری ماژولار واقعی و منطق پول بیرون صفحه؛ تغییر کوچک و قابل برگشت؛ تست واحد پول و مانده و تست دیتابیس/مهاجرت و تست رابط و ساخت قرمز یعنی تحویل ممنوع؛ بازبینی کد و قالب‌بندی خودکار؛ قانون‌ها در ساخت چک شوند؛ خطا و حالت خالی و آفلاین و داده خراب از اول؛ نبود رمز در کد و پشتیبان تست‌شده؛ کارایی روی گوشی واقعی و نسخه انتشار؛ مستندات زنده هم‌زمان با کد؛ متن در muse-built/professional-android-craft) | دستور مستقیم کاربر | 2026-12-31 |

اسکیل‌های منتخب نصب‌شده از کاتالوگ awesome-muse-skills: github_actions_pro، cloudflare_pro، go_pro، cron_monitoring، threejs_for_the_web، seo_site_auditor.

## نامزدها

| مخزن | چرا نگه داشته شده | منبع | تاریخ |
|---|---|---|---|
| https://github.com/rinke-zk/muse-doctor | اولویت بالا: اسکن امنیتی فضای کاری و اسکیل‌ها، MIT، پایتون بدون وابستگی؛ اسکریپتش قبل از هر اجرا کامل خوانده شود | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/OatruDev/muse-hard-lessons-skills | قواعد برگرفته از خطاهای واقعی ایجنت؛ هم‌پوشانی با muse_active_learning بررسی شود؛ کاتالوگ و hard-lessons-quality-guard فقط در گیت‌هاب ذخیره شده‌اند و نصب محلی نیستند | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/HUANG-J-J/muse-skill-scout | جستجو و اسکن امنیتی اسکیل در X، فقط گزارش؛ هم‌پوشانی با همین کار زمان‌بندی‌شده بررسی شود | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/LuoJiangYong/muse-video-skill | برنامه‌ریزی ویدیو، فیلمنامه و استوری‌برد؛ هنگام پروژه‌ی ویدیویی بررسی شود | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/lcx040210-create/muse-skills-catalog | کاتالوگ ۹۰۸ اسکیل با توضیح چینی؛ فقط مرجع جستجو | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/jadysfoo/jadys-ai-radar-skills | رادار اسکیل و پروژه‌های جدید از چند منبع؛ هنگام نیاز به کشف گسترده‌تر | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/4yuying/muse-partner-hub | کیت‌های ماژولار Muse با نصب آزمایشی؛ فقط هنگام نیاز مشخص | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/muse-skill-collection/muse-skills-collection | مجموعه‌ی ۲۹۳ اسکیل؛ فقط تک‌تک و هنگام نیاز | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/jasonbitsmith/muse-skills | مجموعه‌ی اسکیل چینی؛ فقط هنگام نیاز | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/suoha888/muse-swap | تحویل ویدیوی تعویض شخصیت؛ هنگام پروژه‌ی ویدیویی | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/inuro/muse-chat-relay | انتقال زمینه بین چت‌ها؛ هم‌پوشانی با حافظه‌ی داخلی بررسی شود | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/anthropics/skills | اسکیل‌های رسمی Anthropic؛ frontend_design از آن نصب شده است و بقیه هنگام نیاز به اسکیل سند و خلاقیت بررسی می‌شوند | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/vercel-labs/agent-skills | اسکیل‌های رسمی Vercel؛ هنگام کار React و وب | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/obra/superpowers | مجموعه‌ی اسکیل توسعه‌ی نرم‌افزار؛ هنگام نیاز مشخص | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/addyosmani/agent-skills | اسکیل‌های مهندسی نرم‌افزار؛ هنگام نیاز مشخص | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/mattpocock/skills | اسکیل‌های توسعه؛ هنگام نیاز مشخص | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/kajisho5/ffmpeg-skill | اسکیل FFmpeg؛ هنگام کار ویدیو و صدا | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/AgriciDaniel/claude-seo | اسکیل SEO؛ هم‌پوشانی با seo_site_auditor بررسی شود | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | اسکیل طراحی UI و UX؛ هنگام طراحی سایت و Space | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/affaan-m/ECC | مجموعه‌ی بزرگ اسکیل؛ فقط تک‌تک و هنگام نیاز | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/alirezarezvani/claude-skills | مجموعه‌ی اسکیل؛ فقط تک‌تک و هنگام نیاز | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/ComposioHQ/awesome-claude-skills | کاتالوگ اسکیل؛ فقط مرجع جستجو | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/VoltAgent/awesome-agent-skills | کاتالوگ اسکیل ایجنت؛ فقط مرجع جستجو | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/sansan0/TrendRadar | رصد روندها؛ هنگام نیاز به پایش موضوعی | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/blader/humanizer | انسانی‌تر کردن متن؛ هنگام ویرایش متن انگلیسی | جستجوی X در 2026-12-27 | 2026-12-27 |

| https://github.com/relai-ai/agent-eval-loop | ارزیابی اثر اسکیل‌های کدنویسی روی باگ‌های واقعی؛ هنگام سنجش کیفیت اسکیل‌ها | پست FeiziSoheil در X | 2026-12-27 |
| https://github.com/janestreet/agent_skills | مربی سقراطی Jane Street؛ برای کار فعلی کاربر اولویت ندارد | پست RoundtableSpace در X | 2026-12-27 |
| https://github.com/obsidianmd/obsidian-skills | اسکیل‌های رسمی Obsidian؛ هنگام کار با یادداشت‌های Obsidian | پست thegreatest_sv در X | 2026-12-27 |
| https://github.com/eho/agent-skills | مجموعه‌ی اسکیل ایجنت؛ فقط تک‌تک و هنگام نیاز | پست thegreatest_sv در X | 2026-12-27 |
| https://github.com/NVlabs/Skill2Env | پژوهش NVIDIA برای تبدیل اسکیل به محیط آموزش RL؛ مرجع پژوهشی، نه نصب | پست akshay_pachaar در X | 2026-12-27 |
| https://github.com/agentskills/agentskills | مشخصات فرمت باز Agent Skills و SKILL.md؛ مرجع فرمت | پست chenzeling4 در X | 2026-12-27 |
| https://github.com/MengTo/Skills | اسکیل‌های طراحی Meng To برای لندینگ، بازی و صحنه‌های سه‌بعدی؛ هنگام طراحی سایت و Space بررسی شود | پست ll685998568638 در X | 2026-12-27 |
| https://github.com/Leonxlnx/taste-skill | ضد هم‌شکل‌شدن طراحی AI؛ هم‌پوشانی با frontend_design بررسی شود | پست bruc3van در X | 2026-12-27 |
| https://github.com/oil-oil/oil-ui | اسکیل طراحی UI؛ هنگام طراحی سایت بررسی شود | پست bruc3van در X | 2026-12-27 |
| https://github.com/QingYunA/answer-me-with-html | پاسخ HTML تعاملی؛ هم‌پوشانی با Space و ویجت داخلی بررسی شود | پست bruc3van در X | 2026-12-27 |
| https://github.com/JuliusBrussee/caveman | کاهش مصرف توکن با پاسخ فشرده؛ اثرش بر کیفیت پاسخ فارسی بررسی شود | پست bruc3van در X | 2026-12-27 |
| https://github.com/youdotcom-oss/agent-skills | اسکیل‌های رسمی You.com برای جستجو و استخراج؛ نیاز احتمالی به حساب و کلید بررسی شود | پست cheery9998 در X | 2026-12-27 |
| https://github.com/ducdg88/ducpt-skills | مجموعه‌ی اسکیل محتوا و بازاریابی؛ هنگام نیاز مشخص | پست cheery9998 در X | 2026-12-27 |
| https://github.com/nymelly/content-strategist-ominichannel-writer | استراتژی محتوا و بازنویسی چندکاناله؛ هنگام پروژه‌ی محتوایی | پست cheery9998 در X | 2026-12-27 |
| https://github.com/adarsh0044321/core-agent-skills | بسته‌ی ۳۲ اسکیل پرسش‌گری پیش از کدنویسی؛ هم‌پوشانی با اسکیل‌های موجود بررسی شود | پست onchainnotes_ در X | 2026-12-27 |
| https://github.com/typesafe-ai/skills | اسکیل‌های رسمی TypeSafe برای طراحی سیستم تصمیم؛ هنگام نیاز مشخص | پست shao__meng در X | 2026-12-27 |
| https://github.com/K-Dense-AI/scientific-agent-skills | اسکیل‌های علمی؛ برای کار فعلی اولویت ندارد | پست achxvi در X | 2026-12-27 |
| https://github.com/openai/skills | اسکیل‌های رسمی OpenAI؛ کاتالوگ، فقط تک‌تک و هنگام نیاز | پست achxvi در X | 2026-12-27 |
| https://github.com/huggingface/skills | اسکیل‌های رسمی Hugging Face؛ هنگام کار ML بررسی شود | پست achxvi در X | 2026-12-27 |
| https://github.com/win4r/MuseAI-Skills | مجموعه‌ی ۶۸ اسکیل Muse از جمله skill-creator؛ فقط تک‌تک و هنگام نیاز | پست hodu382759 در X | 2026-12-27 |
| https://github.com/sonlovinbot-team/Muse-animated-short-film | تولید فیلم کوتاه انیمیشنی با Muse؛ هنگام پروژه‌ی ویدیویی | پست Linfengveo در X | 2026-12-27 |
| https://github.com/CryptoYuyyy02/stickman-video-director | کارگردانی ویدیوی استیک‌من؛ هنگام پروژه‌ی ویدیویی | پست Linfengveo در X | 2026-12-27 |
| https://github.com/imagineVid/Awesome-muse-video-prompts-and-skills | کاتالوگ پرامپت و اسکیل ویدیوی Muse؛ فقط مرجع | پست Linfengveo در X | 2026-12-27 |
| https://github.com/lottiefiles/motion-design-skill | اسکیل رسمی موشن‌دیزاین Lottie؛ هنگام کار انیمیشن وب | پست Linfengveo در X | 2026-12-27 |
| https://github.com/annnguyentt/anatomy-reveal-skill | اسکیل نمایش آناتومی؛ برای کار فعلی اولویت ندارد | پست Linfengveo در X | 2026-12-27 |
| https://github.com/ScrapeCreators/social-media-research-skills | تحقیق شبکه‌های اجتماعی؛ نیاز احتمالی به حساب و پرداخت بررسی شود | پست lwssfxhj در X | 2026-12-27 |
| https://github.com/kgmkm/muse-grok-x-search | جستجوی X با Grok برای Muse؛ هم‌پوشانی با muse_xkit و نیاز به حساب بررسی شود | پست lwssfxhj در X | 2026-12-27 |
| https://github.com/alchaincyf/nuwa-skill | اسکیل چینی؛ هنگام نیاز مشخص و پس از خواندن کامل | پست lwssfxhj در X | 2026-12-27 |
| https://github.com/mvanhorn/last30days-skill | تحقیق موضوع در ۳۰ روز اخیر؛ هنگام تحقیق روندی بررسی شود | پست lwssfxhj در X | 2026-12-27 |
| https://github.com/Jesseovo/last30days-skill-cn | نسخه‌ی چینی last30days؛ فقط اگر نسخه‌ی اصلی نصب شد مقایسه شود | پست lwssfxhj در X | 2026-12-27 |
| https://github.com/jakubkrehel/skills | مجموعه‌ی اسکیل توسعه و طراحی؛ هنگام نیاز مشخص | پست lwssfxhj در X | 2026-12-27 |
| https://github.com/Israelmusondaayliffe/muse-skills | مجموعه‌ی اسکیل Muse؛ فقط تک‌تک و هنگام نیاز | پست lwssfxhj در X | 2026-12-27 |
| https://github.com/Anil-matcha/awesome-muse-connectors | کاتالوگ کانکتورهای Muse؛ فقط مرجع جستجو | پست lwssfxhj در X | 2026-12-27 |
| https://github.com/Atlas-Agents-Hub/muse-hub | هاب اسکیل Muse؛ فقط مرجع جستجو | پست lwssfxhj در X | 2026-12-27 |
| https://github.com/ezcat207/awesome-meta-muse | کاتالوگ منابع Muse؛ فقط مرجع جستجو | پست lwssfxhj در X | 2026-12-27 |
| https://github.com/oaze-aigc/wechat-official-account-ops-skill | عملیات حساب رسمی WeChat؛ نیاز به حساب و اسکن مدیر، برای کاربر کاربرد ندارد | پست yonex_liu در X | 2026-12-27 |
| https://github.com/zhenbai123/muse-skill-manager | منوی جستجوی اسکیل‌های نصب‌شده؛ هم‌پوشانی با muse.skill_search بررسی شود | پست qf0910qf در X | 2026-12-27 |
| https://github.com/Frio99/muse-ugc-skills | اسکیل‌های ویدیوی UGC؛ هنگام پروژه‌ی ویدیویی | پست Mrzxy91 در X | 2026-12-27 |
| https://github.com/MuseAiBot/MuseAi-Skill-video-editing | تدوین ویدیو با Muse؛ هنگام پروژه‌ی ویدیویی | پست Mrzxy91 در X | 2026-12-27 |
| https://github.com/bungrahman/muse-video-skills | اسکیل‌های ویدیوی Muse؛ هنگام پروژه‌ی ویدیویی | پست Mrzxy91 در X | 2026-12-27 |
| https://github.com/Pluviobyte/saas-growth-agents | ایجنت‌های رشد SaaS؛ برای کار فعلی اولویت ندارد | پست Mrzxy91 در X | 2026-12-27 |
| https://github.com/WenyuChiou/academic-writing-skills | نگارش دانشگاهی؛ برای کار فعلی اولویت ندارد | پست Mrzxy91 در X | 2026-12-27 |
| https://github.com/doloopz94/doloopz-muse-skills | مجموعه‌ی اسکیل Muse؛ فقط تک‌تک و هنگام نیاز | پست Mrzxy91 در X | 2026-12-27 |
| https://github.com/Chisiki1/muse-agent-operations-kit | کیت عملیات ایجنت Muse؛ هم‌پوشانی با muse_active_learning بررسی شود | پست Mrzxy91 در X | 2026-12-27 |
| https://github.com/erick-hj010/muse-self-guide | راهنمای خودشناسی Muse؛ هنگام نیاز مشخص | پست Mrzxy91 در X | 2026-12-27 |
| https://github.com/x-half/voice-clone-tts | کلون صدا و TTS برای روایت ویدیو بدون کلید API؛ اسکریپت و مدلش پیش از هر نصب کامل بررسی شود | پست xuxiaoxiao666 در X | 2026-12-27 |
| https://github.com/tradermonty/claude-trading-skills | اسکیل‌های معامله‌گری؛ برای کار فعلی اولویت ندارد و نصب خودکار نمی‌شود | پست Mrzxy91 در X | 2026-12-27 |
| https://github.com/obra/muse-skills | پشتیبان روزانه‌ی کاتالوگ اسکیل‌های داخلی Muse؛ مرجع تشخیص تکراری بودن پیش از نصب | پست XINDR365 در X | 2026-12-27 |
| https://github.com/warpdotdev/common-skills | اسکیل pr-walkthrough برای مرور تعاملی PR؛ هنگام نیاز به بازبینی PR بررسی شود، نصب‌کننده‌ی npx آن اجرا نمی‌شود | پست zachlloydtweets در X | 2026-12-28 |
| https://github.com/lonely-dance-lab/muse-real-person-skill | دستور ویدیوی واقع‌نمای آدم‌ها با حس فیلم‌برداری موبایل و ۹۰ پرامپت آماده؛ هنگام پروژه‌ی ویدیویی و پس از بررسی هم‌پوشانی با muse_video_prompt | پست DadWhoBuilds در X | 2026-12-28 |
| https://github.com/jacobwell/muse-skills | فهرست ۷۲ اسکیل داخلی Muse؛ مرجع تشخیص توان داخلی و تکراری بودن، نه نصب یکجا | پست jackxiongtzos در X | 2026-12-28 |
| https://github.com/jdtimothy/muse-charm-apps-demo | راهنما و اسکیل ساخت اپ و Space برای Muse Charm با حسگر و هپتیک؛ هنگام پروژه‌ی Charm و Space بررسی شود | پست _JoshuaTimothy در X | 2026-12-28 |
| https://github.com/openai/plugins | پلاگین‌ها و اسکیل‌های رسمی منتخب OpenAI برای Codex؛ کاتالوگ، فقط تک‌تک و هنگام نیاز و پس از بررسی نیاز به حساب | پست LycorisX666 در X | 2026-12-28 |
| https://github.com/RunSpaceSoftware/muse-telegram-relay | رله‌ی ربات تلگرام به‌عنوان کانال دوطرفه‌ی Muse با شنونده‌ی systemd و هوک بیدارباش، MIT؛ نصب خودکار ممنوع: توکن ربات، سرویس دائمی و کانال بیرونی به ایجنت شخصی می‌خواهد و تأیید تلگرامی را برای تأییدهای خود ایجنت معتبر می‌شمارد؛ فقط با تصمیم صریح کاربر و پس از خواندن کامل همه‌ی اسکریپت‌ها | پست DadWhoBuilds در X | 2026-12-29 |

| https://github.com/Jeh3no/Godot-simple-FPS-weapon-system | [سه‌بعدی و Space] سیستم سلاح FPS برای Godot؛ فقط هنگام پروژه‌ی بازی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/limbonaut/limboai | [سه‌بعدی و Space] هوش دشمن و behavior tree برای Godot؛ فقط هنگام پروژه‌ی بازی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/TokisanGames/Terrain3D | [سه‌بعدی و Space] زمین و نقشه‌ی سه‌بعدی Godot؛ فقط هنگام پروژه‌ی بازی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/TokisanGames/Sky3D | [سه‌بعدی و Space] آسمان سه‌بعدی Godot؛ فقط هنگام پروژه‌ی بازی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/francosae/maneki-vfx | [سه‌بعدی و Space] افکت انفجار و VFX برای Godot؛ فقط هنگام پروژه‌ی بازی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/chr15m/jsfxr | [ویدیو و محتوا] ساخت افکت صوتی با کد؛ برای ویدیو و بازی هنگام نیاز | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/bitwes/Gut | [توسعه و گیت‌هاب] چارچوب تست GUT برای Godot؛ فقط هنگام پروژه‌ی Godot | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/open-saas-directory/awesome-native-macosx-apps | [توسعه و گیت‌هاب] فهرست اپ‌های نیتیو macOS؛ لینک نامرتبط در پست پرامپت ویدیو بود و اولویت ندارد | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/zhenbai123/GPT-code-video-skills | [ویدیو و محتوا] مجموعه‌ی بزرگ اسکیل ویدیویی با ادعای ۶۶۲ اسکیل؛ فقط تک‌تک و هنگام پروژه‌ی ویدیویی، نه نصب یکجا | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/Jasper1277/muse-video-replica | [ویدیو و محتوا] بازسازی ویدیوی مرجع؛ ریسک کپی‌رایت و شباهت؛ هنگام پروژه‌ی ویدیویی و پس از بررسی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/jiajinchen211320-alt/muse-hot-dance-director | [ویدیو و محتوا] پرامپت کلیپ رقص ترند؛ اولویت پایین | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/museaigen/awesome-muse-prompts | [ویدیو و محتوا] کاتالوگ پرامپت آماده‌ی Muse؛ فقط مرجع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/tianlaiyinge/cinematic-video-master | [ویدیو و محتوا] ساخت ویدیوی سینمایی؛ هم‌پوشانی با muse_video_prompt بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/doorlessai/explainer-video | [ویدیو و محتوا] سبک‌های ویدیوی توضیحی؛ برای محتوای فارسی هنگام پروژه‌ی ویدیویی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/atharvamhaske/viral-hook-launch | [ویدیو و محتوا] ویدیوی معرفی کوتاه از لینک؛ هنگام پروژه‌ی ویدیویی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/ethanplusai/designtaste | [طراحی و سایت] الهام و اسکیل طراحی فرانت‌اند؛ هم‌پوشانی با frontend_design بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/TiElixir/blender-anything | [سه‌بعدی و Space] بازسازی صحنه‌ی فیلم‌برداری‌شده با موبایل به سه‌بعدی در Blender؛ هنگام کار سه‌بعدی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/Leonxlnx/earshot | [ویدیو و محتوا] سنتز افکت صوتی با کد؛ هنگام پروژه‌ی ویدیویی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/Leonxlnx/cinetic | [ویدیو و محتوا] کلیپ موشن تبلیغاتی محصول؛ هنگام پروژه‌ی ویدیویی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/motion-canvas/motion-canvas | [ویدیو و محتوا] گرافیک و ارائه‌ی متحرک با TypeScript؛ برای ویدیو و محتوای فارسی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/mattdesl/gifenc | [ویدیو و محتوا] ساخت GIF متحرک با کد؛ هنگام نیاز محتوایی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/motiondivision/motion | [طراحی و سایت] کتابخانه‌ی انیمیشن و ترنزیشن وب؛ برای رادار جهان و سایت کانفیگ هنگام نیاز، با توجه به حجم باندل | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/CreateJS/TweenJS | [طراحی و سایت] انیمیشن ویژگی‌های آبجکت در وب؛ مرجع کتابخانه‌ای | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/pmndrs/react-spring | [طراحی و سایت] انیمیشن فیزیک‌محور React؛ برای رادار جهان هنگام نیاز | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/theatre-js/theatre | [طراحی و سایت] ویرایشگر تایم‌لاین بصری برای HTML و SVG و سه‌بعدی؛ هنگام کار موشن | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/jonobr1/two.js | [طراحی و سایت] گرافیک دوبعدی با SVG و Canvas و WebGL؛ برای نمودار و نقشه‌ی تعاملی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/airbnb/lottie-web | [طراحی و سایت] رندر انیمیشن وکتوری Lottie در مرورگر؛ هم‌پوشانی با lottiefiles/motion-design-skill بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/franciscop/ola | [طراحی و سایت] ترنزیشن نرم بین مقادیر در حال تغییر؛ مرجع کتابخانه‌ای | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/unconed/mathbox | [طراحی و سایت] نمودار ریاضی متحرک و WebGL تعاملی؛ اولویت پایین | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/konvajs/konva | [طراحی و سایت] گرافیک دوبعدی تعاملی روی Canvas؛ برای نقشه و نمودار تعاملی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/mrdoob/three.js | [سه‌بعدی و Space] موتور سه‌بعدی وب؛ همین حالا در اتاق سه‌بعدی استفاده می‌شود و اسکیل threejs_for_the_web نصب است؛ مرجع، نه نصب تازه | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/jeremyckahn/shifty | [طراحی و سایت] موتور تویین سبک جاوااسکریپت؛ مرجع کتابخانه‌ای | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/lume/lume | [سه‌بعدی و Space] تجربه‌ی سه‌بعدی و صحنه‌ی متحرک وب؛ هنگام کار Space | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/juliangarnier/anime | [طراحی و سایت] انیمیشن HTML و CSS و SVG و JS؛ برای موشن سایت‌ها هنگام نیاز | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/google-labs-code/stitch-skills | [طراحی و سایت] اسکیل‌های رسمی Google Labs برای UI و DESIGN.md و کامپوننت React؛ سازگاری با Muse هنگام نیاز بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/sickn33/agentic-awesome-skills | [مدیریت اسکیل و حافظه] کاتالوگ بیش از ۳۹۰۰ اسکیل؛ فقط مرجع جستجو، نصب یکجا ممنوع و وتینگ انبوه ممکن نیست | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/nexu-io/open-design | [طراحی و سایت] ابزار طراحی AI برای پروتوتایپ و سایت و اسلاید و موشن؛ هنگام طراحی بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/superdesigndev/superdesign | [طراحی و سایت] ایجنت طراحی محصول متن‌باز با چند طرح هم‌زمان؛ هنگام طراحی بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/DavidHDev/react-bits | [طراحی و سایت] کامپوننت‌های تعاملی React؛ برای رادار جهان گزینشی و سبک | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/magicuidesign/magicui | [طراحی و سایت] افکت‌های انیمیشنی کپی‌پیستی برای لندینگ؛ گزینشی و با توجه به حجم باندل | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/nateherkai/scroll-craft | [طراحی و سایت] اسکیل سایت اسکرول‌محور؛ هم‌پوشانی با frontend_design بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/MengTo/threeui | [سه‌بعدی و Space] کامپوننت‌های Three.js و WebGL با پیش‌نمایش؛ برای اتاق سه‌بعدی و Space | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/guillermolg00/morphicons | [طراحی و سایت] مورف نرم بین آیکون‌های SVG با فیزیک فنر؛ مطابق قانون آیکون SVG کاربر | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/megh-bari/pattern-craft | [طراحی و سایت] پترن و گرادیان CSS برای Tailwind؛ مرجع طراحی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/kepano/flexoki | [طراحی و سایت] پالت رنگ کم‌خستگی چشم؛ مرجع طراحی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/rektdeckard/departure-mono | [طراحی و سایت] فونت مونو پیکسلی رایگان؛ مجوز و پشتیبانی فارسی قبل از استفاده بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/bernaferrari/FigmaToCode | [طراحی و سایت] تبدیل لایه‌ی Figma به کد؛ نیاز احتمالی به حساب Figma بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/na-bey/gait-motion | [سه‌بعدی و Space] تولید خودکار راه‌رفتن و دویدن برای Blender؛ برای شخصیت اتاق سه‌بعدی هنگام نیاز | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/gokayfem/conceptual-smooth-rigging | [سه‌بعدی و Space] اسکیل ریگینگ اسکلت شخصیت برای ایجنت؛ برای شخصیت سه‌بعدی هنگام نیاز | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/flohoeller/affectui | [طراحی و سایت] کامپوننت‌های آماده‌ی UI؛ هنگام طراحی رادار جهان بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/prathameshagrawal/design-anti-slop | [طراحی و سایت] بهبود ساختار و طراحی رابط ضد قالبی؛ هم‌پوشانی با frontend_design بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/pbakaus/impeccable | [طراحی و سایت] بازبینی طراحی و کشف عیب‌های رابط؛ اولویت بررسی برای ممیزی طراحی سایت‌ها | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/LeoStehlik/no-slop-ui | [طراحی و سایت] بهبود طراحی داشبورد ضد قالبی؛ برای داشبورد سایت کانفیگ و رادار جهان | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/agshinrajabov/no-slop-design | [طراحی و سایت] شروع طراحی با مودبورد؛ هم‌پوشانی با frontend_design بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/Nutlope/hallmark | [طراحی و سایت] طراحی صفحات برند؛ هنگام طراحی بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/emilkowalski/skills | [طراحی و سایت] بهبود موشن و انیمیشن رابط؛ هنگام کار موشن سایت‌ها | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/EL4CTEO/blender-skills | [سه‌بعدی و Space] مجموعه اسکیل Blender برای اسکلت و مو و لباس و نور؛ اسکریپت‌ها قبل از نصب کامل خوانده شوند | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/makehumancommunity/mpfb2 | [سه‌بعدی و Space] انسان آماده در Blender؛ برای شخصیت سه‌بعدی هنگام نیاز | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/azakhary/humanoit | [سه‌بعدی و Space] ساخت صورت و مو و لباس در مرورگر بدون Blender؛ هنگام کار شخصیت | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/vibegameengine/mesh-2-hair | [سه‌بعدی و Space] تبدیل توده‌ی مو به رشته‌های قابل شانه؛ هنگام کار شخصیت سه‌بعدی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/maria-korosteleva/GarmentCode | [سه‌بعدی و Space] الگوی خیاطی با کد بر اساس اندازه‌ی کاراکتر؛ اولویت پایین | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/Arminando/GameRig | [سه‌بعدی و Space] اسکلت آماده‌ی موتور بازی؛ هنگام کار شخصیت | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/kevintngo/handcraft | [سه‌بعدی و Space] ۶۴ انیمیشن حرکت دست برای شخصیت سه‌بعدی؛ قبلاً در SAVED-LINKS هم ذخیره شده بود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/CloudAI-X/threejs-skills | [سه‌بعدی و Space] اسکیل‌های AI برای Three.js؛ هم‌پوشانی با threejs_for_the_web نصب‌شده بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/pmndrs/react-three-fiber | [سه‌بعدی و Space] React برای صحنه‌ی سه‌بعدی وب؛ اگر اتاق سه‌بعدی به React منتقل شد | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/pmndrs/drei | [سه‌بعدی و Space] کمک‌ابزارهای react-three-fiber؛ همراه همان پروژه | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/paper-design/shaders | [سه‌بعدی و Space] شیدرهای آماده برای وب؛ برای اتاق سه‌بعدی و پس‌زمینه‌ی سایت | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/pmndrs/postprocessing | [سه‌بعدی و Space] پس‌پردازش و گلو برای صحنه‌ی سه‌بعدی؛ با احتیاط در عملکرد | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/sparkjsdev/spark | [سه‌بعدی و Space] اسکن و رندر سه‌بعدی در وب؛ هنگام نیاز Space | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/google/model-viewer | [سه‌بعدی و Space] نمایشگر مدل سه‌بعدی گوگل در وب؛ برای نمایش مدل در سایت | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/dgreenheck/webgpu-claude-skill | [سه‌بعدی و Space] اسکیل WebGPU برای ایجنت؛ اسکریپت‌ها قبل از نصب خوانده شوند | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/shadcn-ui/ui | [طراحی و سایت] کتابخانه‌ی کامپوننت UI؛ برای رادار جهان هنگام نیاز، نه نصب هم‌زمان همه‌ی فهرست | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/lucide-icons/lucide | [طراحی و سایت] آیکون‌های متن‌باز SVG؛ مطابق قانون آیکون SVG کاربر، برای هر دو سایت | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/apache/echarts | [طراحی و سایت] نمودار و دیتاویز؛ برای داشبورد سایت کانفیگ و رادار جهان | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/excalidraw/excalidraw | [طراحی و سایت] دیاگرام دست‌کش؛ برای دیاگرام معماری کالکتور | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/penpot/penpot | [طراحی و سایت] ابزار طراحی متن‌باز؛ سلف‌هاست آن نگهداری دارد و اولویت پایین | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/codecrafters-io/build-your-own-x | [توسعه و گیت‌هاب] آموزش ساخت Git و Docker و دیتابیس از صفر؛ مرجع یادگیری، کد نمونه بدون خواندن اجرا نمی‌شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/public-apis/public-apis | [تحقیق و خواندن وب/X] فهرست APIهای رایگان؛ ایده‌ی منبع داده برای رادار جهان، بعضی APIها کلید و پرداخت می‌خواهند | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/practical-tutorials/project-based-learning | [توسعه و گیت‌هاب] آموزش پروژه‌محور؛ مرجع یادگیری عمومی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/Shubhamsaboo/awesome-llm-apps | [توسعه و گیت‌هاب] اپ‌های ایجنت و RAG؛ اجرای آن‌ها کلید API می‌خواهد و فقط الگو گرفته می‌شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/Donchitos/Claude-Code-Game-Studios | [سه‌بعدی و Space] چارچوب استودیوی بازی با ایجنت؛ فقط هنگام پروژه‌ی بازی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/undreamai/LLMUnity | [سه‌بعدی و Space] NPC سخنگو در Unity؛ خارج از پروژه‌های فعلی و اولویت پایین | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/hexgrad/kokoro | [ویدیو و محتوا] TTS متن‌باز Kokoro؛ پشتیبانی فارسی و اندازه‌ی مدل قبل از هر استفاده بررسی شود، دانلود مدل خودکار انجام نمی‌شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/MirrorNetworking/Mirror | [سه‌بعدی و Space] مالتی‌پلیر Unity؛ خارج از پروژه‌های فعلی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/heygen-com/hyperframes | [ویدیو و محتوا] ساخت تریلر و ویدیوی معرفی با فریم‌های HTML؛ برای ویدیوی معرفی سایت‌ها هنگام نیاز | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/PixarAnimationStudios/OpenUSD | [سه‌بعدی و Space] فرمت فایل صحنه‌ی سه‌بعدی USD؛ مرجع هنگام کار سه‌بعدی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/domlysz/BlenderGIS | [سه‌بعدی و Space] وارد کردن داده‌ی GIS به Blender؛ اولویت پایین | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/EatTheFuture/camera_shakify | [ویدیو و محتوا] لرزش دوربین برای Blender؛ هنگام پروژه‌ی ویدیویی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/gregzaal/Gaffer | [سه‌بعدی و Space] نورپردازی Blender؛ هنگام کار سه‌بعدی | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/freemocap/freemocap | [سه‌بعدی و Space] موکپ متن‌باز؛ داده‌ی بدن و حریم خصوصی هنگام استفاده بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| اسکیل موشن uxdamini (@lucass0x) — https://uxdamini-skills.pages.dev | [طراحی و سایت] اسکیل موشن‌دیزاین UI روی Cloudflare Pages بدون ریپوی گیت‌هاب؛ سورس و فایل‌ها قبل از هر نصب کامل خوانده شوند | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| dxstudio prompts — https://dxstudio.dev/prompts/?lang=zh | [ویدیو و محتوا] کتابخانه‌ی پرامپت ویدیوهای وایرال؛ بازسازی ویدیوی آدم واقعی ریسک کپی‌رایت و شباهت دارد و اولویت پایین است | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| Motion Lab (patch.gg) — https://patch.gg/blendi/motion-lab | [سه‌بعدی و Space] دموی مقایسه‌ی ویدیوی AI با انیمیشن اسکلتی و خروجی Blender و Three.js؛ سایت ثالث ناشناس، فقط مرجع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| inspora.design — https://inspora.design | [طراحی و سایت] الهام منوی گلس‌مورفیک؛ فقط مرجع بصری و با احتیاط در کنتراست و دسترس‌پذیری | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| مرجع‌های طراحی blurrhaus (orbui و awesmos و shapeof.ai و fontshare و tweakcn و realtimecolors و phosphoricons و unicorn.studio و ditther و zcut) — https://phosphoricons.com | [طراحی و سایت] ده سایت مرجع طراحی؛ phosphoricons برای آیکون SVG و realtimecolors و tweakcn و shapeof.ai و unicorn.studio برای هر دو سایت؛ مجوز فونت و آیکون و قالب و پلن پولی قبل از استفاده بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| مرجع‌های طراحی Ethanm876 (recordmee و lounchpad و cta.gallery و landingfolio و reactbits و affectui) — https://reactbits.dev | [طراحی و سایت] مرجع بصری ضد قالبی‌شدن سایت؛ بخشی از پرامپت‌های اسکرول پولی است و پرداخت و ورود بدون بررسی جداگانه انجام نمی‌شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| مرجع‌های طراحی edosan_ai (godly.website و neaticons و shotreel و motionin.design و modulify و wedoflow و landdding و wonderlist و theinternetdesigns و cta.gallery) — https://godly.website | [طراحی و سایت] یازده مرجع طراحی لندینگ و آیکون و موشن؛ فقط مرجع بصری، مجوز آیکون و قالب و نیاز به ثبت‌نام و پرداخت نامشخص است | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| کتابخانه‌های UI neropursue (HorizonX و Affect و Arc UI و Boardui و Bencho و Grainient و transitions) — https://transitions.dev | [طراحی و سایت] هفت سایت UI ضد قالبی بدون جزئیات فریم‌ورک و قیمت و مجوز؛ هرکدام قبل از استفاده جدا بررسی شود | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| ویدیوهای داشبورد Monetrix1 — https://x.com/Monetrix1/status/2137542937470742951 | [ویدیو و محتوا] چهار ویدیوی داشبورد UI بدون نام ابزار و لینک؛ فقط الهام بصری داشبورد | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| اصطلاح‌های گرافیک BeyondTheBoxCN — https://x.com/BeyondTheBoxCN/status/2137420781609255211 | [سه‌بعدی و Space] دوازده اصطلاح گرافیک و سه‌تای کم‌هزینه‌ی contact shadows و atmospheric fog و ACES با bloom ملایم برای اتاق سه‌بعدی؛ ابزار و نصبی ندارد | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |

| https://github.com/MuseAiBot/Top-MuseAi-Projects | کاتالوگ پروژه‌های Muse (ادعای پست: ۲۳۷ پروژه)؛ فقط مرجع جستجو، نصب یکجا نمی‌شود | پست dawei38 در X | 2026-12-30 |
| https://github.com/garrytan/gstack | در فهرست ابزار و اسکیل Layton_Gott آمده؛ ماهیت، مجوز و هم‌پوشانی با اسکیل‌های موجود قبل از هر نصب بررسی شود | پست Layton_Gott در X | 2026-12-30 |
| https://github.com/rtk-ai/rtk | در فهرست Layton_Gott آمده؛ ماهیت و نیاز احتمالی به حساب یا اسکریپت قبل از هر نصب بررسی شود | پست Layton_Gott در X | 2026-12-30 |
| https://github.com/mksglu/context-mode | در فهرست Layton_Gott آمده؛ هم‌پوشانی با حافظه و مدیریت زمینه‌ی داخلی بررسی شود | پست Layton_Gott در X | 2026-12-30 |
| https://github.com/jarrodwatts/claude-hud | در فهرست Layton_Gott آمده؛ برای کار فعلی کاربر اولویت ندارد و قبل از هر نصب کامل خوانده شود | پست Layton_Gott در X | 2026-12-30 |
| https://github.com/KnowifyLab/Understand-Anything | در فهرست Layton_Gott آمده؛ ماهیت، مجوز و اسکریپت‌هایش قبل از هر نصب بررسی شود | پست Layton_Gott در X | 2026-12-30 |
| https://github.com/tirth8205/code-review-graph | در فهرست Layton_Gott آمده؛ هنگام نیاز به بازبینی کد و پس از بررسی هم‌پوشانی با ابزارهای موجود | پست Layton_Gott در X | 2026-12-30 |
| https://github.com/alibaba/open-code-review | در فهرست Layton_Gott آمده؛ هنگام نیاز به بازبینی کد، نیاز احتمالی به حساب و کلید بررسی شود | پست Layton_Gott در X | 2026-12-30 |
| https://github.com/pmndrs/react-three-rapier | [سه‌بعدی و Space] فیزیک برای react-three-fiber؛ فقط اگر اتاق سه‌بعدی به React منتقل شد | پست likspacex در X | 2026-12-30 |
| https://github.com/Alchemist0823/three.quarks | [سه‌بعدی و Space] سیستم ذره‌ای برای Three.js؛ هنگام کار سه‌بعدی و با احتیاط در عملکرد | پست likspacex در X | 2026-12-30 |
| https://github.com/cocopon/tweakpane | [طراحی و سایت] پنل کنترل پارامتر برای نمونه‌های تعاملی؛ مرجع کتابخانه‌ای | پست likspacex در X | 2026-12-30 |
| https://github.com/greensock/GSAP | [طراحی و سایت] کتابخانه‌ی انیمیشن وب؛ برای موشن سایت‌ها هنگام نیاز، با توجه به مجوز و حجم باندل | پست likspacex در X | 2026-12-30 |
| https://github.com/ManimCommunity/manim | [ویدیو و محتوا] انیمیشن آموزشی با کد؛ برای محتوای فارسی هنگام پروژه‌ی ویدیویی | پست likspacex در X | 2026-12-30 |
| https://github.com/m-bain/whisperX | [ویدیو و محتوا] رونویسی گفتار با زمان‌بندی؛ دانلود مدل و پشتیبانی فارسی قبل از هر استفاده بررسی شود | پست likspacex در X | 2026-12-30 |
| https://github.com/elayadesign/ai-design-skills | [طراحی و سایت] دو اسکیل طراحی لندینگ و موشن (landing-page-design و design-to-motion)؛ هم‌پوشانی با frontend_design و web_design_guidelines بررسی شود و فقط هنگام نیاز طراحی | پست designertom در X | 2026-12-30 |
| https://github.com/samber/cc-skills-golang | [توسعه و گیت‌هاب] مجموعه‌ی ۴۶ اسکیل Go (MIT) از جمله هم‌زمانی، خطا، ایمنی و lint؛ بیشترشان با go_pro و go_security_audit و go_dependency_audit هم‌پوشانی دارند و نصب نشدند؛ تک‌تک و هنگام نیاز مشخص به موضوعی که اسکیل‌های موجود پوشش نمی‌دهند بررسی شود، نصب‌کننده‌ی npx آن اجرا نمی‌شود | پست n7wb1l در X | 2026-12-31 |
| https://github.com/Jakeschincariol/youtube-agent-skill | [ویدیو و محتوا] مجموعه اسکیل تولید محتوای یوتیوب (ایده، سناریو، سئو، تحلیل)؛ هنگام پروژه‌ی ویدیویی و پس از خواندن کامل و بررسی نیاز به حساب بررسی شود | پست codecloude در X | 2026-12-31 |
| https://github.com/Jakeschincariol/chatgpt-youtube-agent-skill | [ویدیو و محتوا] نسخه‌ی مرتبط با اسکیل یوتیوب بالا؛ تفاوت و هم‌پوشانی‌اش با youtube-agent-skill هنگام پروژه‌ی ویدیویی مقایسه شود | پست codecloude در X | 2026-12-31 |
| https://github.com/KuangshiAi/SciVisAgentSkills | [تحقیق و خواندن وب/X] اسکیل‌های مصورسازی علمی؛ برای کار فعلی کاربر اولویت ندارد و وابستگی‌های پایتونش قبل از هر نصب بررسی شود | پست CommunismHaruh1 در X | 2026-12-31 |
| https://github.com/Dicklesworthstone/flywheel_tools_assembler | [توسعه و گیت‌هاب] ابزار اسمبلر برای پورت کم‌سطح ابزارهای ایجنت؛ خود مخزن اسکیل نیست و نویسنده از اسکیل ایجنتی آینده برای این روش گفته است؛ فقط وقتی اسکیلش منتشر شد و هنگام نیاز مشخص بررسی شود | پست doodlestein در X | 2026-12-31 |

| https://github.com/erkamyaman/unslop-anything | [طراحی و سایت] اسکیل پیدا و اصلاح ظاهر قالبی AI در رابط؛ با no_slop_ui نصب‌شده هم‌پوشانی دارد و فقط اگر خلأ مشخصی ماند، پس از خواندن کامل بررسی شود | پست 0xrivvian در X | 2026-12-31 |
| https://github.com/uiverse-io/galaxy | [طراحی و سایت] گالری دکمه و کلید وب آماده کپی؛ مرجع الهام، کدش بدون بررسی مجوز و کیفیت کپی نمی‌شود | پست 0xrivvian در X | 2026-12-31 |
| https://github.com/nolly-studio/cult-ui | [طراحی و سایت] کامپوننت‌های وب React از جمله Dynamic Island؛ برای اپ بومی فقط ایده، هنگام کار وب بررسی شود | پست 0xrivvian در X | 2026-12-31 |
| https://github.com/ibelick/ui-skills | [طراحی و سایت] اسکیل‌های ساخت صفحه تمیز؛ هم‌پوشانی با frontend_design و no_slop_ui و web_design_guidelines قبل از نصب بررسی شود | پست 0xrivvian در X | 2026-12-31 |
| https://github.com/jakubkrehel/make-interfaces-feel-better | [طراحی و سایت] جزئیات ریز حس رابط و کلیک؛ هنگام پرداخت نهایی اپ و پس از خواندن کامل بررسی شود | پست 0xrivvian در X | 2026-12-31 |
| https://github.com/davidjerleke/embla-carousel | [طراحی و سایت] کتابخانه اسلایدر وب؛ برای اپ بومی کاربرد مستقیم ندارد، هنگام سایت لازم شود | پست 0xrivvian در X | 2026-12-31 |
| https://github.com/greensock/gsap-skills | [طراحی و سایت] اسکیل‌های انیمیشن GSAP برای وب؛ هنگام کار انیمیشن سایت و پس از بررسی مجوز GSAP | پست 0xrivvian در X | 2026-12-31 |
| https://github.com/OpenMontageInc/OpenMontage | [ویدیو و محتوا] ساخت ویدیوی کامل از متن؛ سنگین و احتمال نیاز به حساب و کلید، فقط هنگام پروژه ویدیویی و پس از وتینگ کامل | پست 0xrivvian در X | 2026-12-31 |
| https://github.com/Rick-newbit/memory-curator | [مدیریت اسکیل و حافظه] اسکیل متنی مرتب‌سازی حافظه بلندمدت با برچسب منسوخ و سطل زباله ۷+۷ روزه؛ اسکن rinse تمیز (۱۰۰) ولی با سیستم حافظه و پاک‌سازی ۲۰۲۶-۱۲-۳۰ هم‌پوشانی دارد و مجوزش MIT+NO CLAUDE سفارشی است؛ تأیید کاربر فقط برای حذف نهایی است و به‌روزرسانی را قفل نمی‌کند؛ نصب نشد | پست Diko6677 در X | 2026-12-31 |
| https://github.com/mem0ai/mem0 | [مدیریت اسکیل و حافظه] لایه حافظه متن‌باز Apache-2.0؛ نسخه کامل به کلید API مدل و پایگاه برداری یا حساب ابری نیاز دارد و با حافظه داخلی Muse تکراری است؛ نصب نشد، فقط اگر روزی حافظه بیرونی لازم شد | پست Diko6677 در X | 2026-12-31 |
| https://github.com/bilalgursen/liquid-glass | [طراحی و سایت] کامپوننت liquid glass سبک آیفون برای React؛ فقط مرجع الهام وب، برای اپ بومی کاربرد مستقیم ندارد و چیزی نصب یا کپی نشد | پست bray8den در X | 2026-12-31 |
| https://github.com/Kyant0/AndroidLiquidGlass | [طراحی و سایت] افکت شیشه‌ای اندروید با blur و refraction و نمونه نوار پایین و دکمه و اسلایدر؛ نامزد بررسی آینده برای ناوبری شیشه‌ای اپ جعبه‌سازی، قبل از هر استفاده مجوز و وابستگی و کارایی روی گوشی واقعی وتینگ شود؛ نصب نشد | پست bray8den در X | 2026-12-31 |
| https://github.com/0kzh/glisse | [طراحی و سایت] کتابخانه liquid glass برای React؛ فقط مرجع الهام وب، هنگام کار وب و پس از بررسی مجوز | پست bray8den در X | 2026-12-31 |
| https://github.com/AndrewPrifer/liquid-dom | [طراحی و سایت] افکت liquid glass روی DOM با WebGPU؛ فقط مرجع الهام وب، برای اپ بومی کاربرد مستقیم ندارد | پست bray8den در X | 2026-12-31 |
| https://github.com/sdegenaar/liquid_glass_widgets | [طراحی و سایت] ویجت‌های liquid glass برای Flutter؛ اپ جعبه‌سازی بومی Kotlin است، پس فقط مرجع الهام | پست bray8den در X | 2026-12-31 |
| https://github.com/Jani-shiv/awesome-muse-skills | [مدیریت اسکیل و حافظه] کتابخانه‌ی ۴۴ اسکیل متنی Muse (MIT، ساخته‌شده 2026-12-29) برای حوزه‌هایی مثل حافظه، تحقیق، DevOps، SEO و اتوماسیون؛ بیشترشان با اسکیل‌های داخلی و نصب‌شده هم‌پوشانی دارند و کاتالوگ یکجا نصب نمی‌شود؛ فقط تک‌تک و هنگام خلأ مشخص، پس از خواندن کامل بررسی شود | پست onchainnotes_ در X | 2026-12-31 |
| https://github.com/nyosegawa/muse-talk | [ویدیو و محتوا] در فهرست ۸ اسکیل ویدیویی Muse آمده است؛ هنگام پروژه‌ی ویدیویی و پس از خواندن کامل SKILL.md و اسکریپت‌ها و بررسی هم‌پوشانی با muse_video_prompt بررسی شود؛ نصب نشد | پست denispodd_17 در X | 2027-01-01 |
| https://github.com/anthropics/knowledge-work-plugins | [مدیریت اسکیل و حافظه] پلاگین‌های رسمی Anthropic برای کار دانشی (فروش، حقوقی، مالی)؛ برای کار فعلی کاربر اولویت ندارد و کاتالوگ یکجا نصب نمی‌شود؛ فقط تک‌تک و هنگام نیاز مشخص، پس از خواندن کامل بررسی شود | پست yurshevv در X | 2027-01-01 |
| https://github.com/NVIDIA/skills | [توسعه و گیت‌هاب] کاتالوگ رسمی اسکیل‌های NVIDIA (ادعای پست: بیش از ۵۰۰ اسکیل از مخزن‌های محصول NVIDIA)؛ کاتالوگ یکجا نصب نمی‌شود و بیشترش به GPU و محصول‌های NVIDIA مربوط است؛ فقط تک‌تک و هنگام نیاز مشخص بررسی شود | پست yurshevv در X | 2027-01-01 |
| https://github.com/microsoft/skills | [توسعه و گیت‌هاب] کاتالوگ رسمی اسکیل‌های Microsoft برای Azure (ادعای پست: ۱۷۵ اسکیل و قالب AGENTS.md)؛ کاربر روی Azure نیست و کاتالوگ یکجا نصب نمی‌شود؛ فقط هنگام نیاز مشخص به Azure بررسی شود | پست yurshevv در X | 2027-01-01 |
| https://github.com/awslabs/cli-agent-orchestrator | [اتوماسیون و زمان‌بندی] ابزار رسمی AWS برای اجرای هم‌زمان چند ایجنت خط فرمان (Claude Code و Codex و Kiro) زیر یک ایجنت رئیس؛ خود مخزن اسکیل نیست و اجرای ایجنت‌های دیگر سطح دسترسی بالایی می‌خواهد؛ نصب خودکار ممنوع، فقط با تصمیم صریح کاربر و پس از خواندن کامل کد | پست yurshevv در X | 2027-01-01 |

| https://github.com/komako-workshop/stringers | اسکیل و گالری سبک‌های UI موبایل Stringers با DESIGN.md عددی؛ فقط مرجع طراحی و نامزد وتینگ، نصب نشده و دستور نصب آماده سایت اجرا نشد؛ برای اپ جعبه‌سازی ایده DESIGN.md خودمان مفید است | پست komako2026 در X | 2027-01-01 |

تکراری‌های دسته‌ی 2026-12-29 که دوباره ثبت نشدند: `Jonnyhlkw/muse-xkit` (نصب‌شده (muse_xkit))؛ `shuo4476-ship-it/muse-active-learning` (نصب‌شده (muse_active_learning))؛ `Panniantong/Agent-Reach` (نصب‌شده‌ی هسته‌ای (agent_reach))؛ `masonmosen/muse-video-prompt-skill` (نصب‌شده (muse_video_prompt))؛ `anthropics/skills` (بخشی نصب‌شده (frontend_design) و در نامزدها بود)؛ `nextlevelbuilder/ui-ux-pro-max-skill` (نامزد موجود)؛ `Leonxlnx/taste-skill` (نامزد موجود)؛ `suoha888/muse-swap` (نامزد موجود؛ تعویض چهره است و نصب خودکارش ممنوع می‌ماند)؛ `x-half/voice-clone-tts` (نامزد موجود؛ کلون صداست و نصب خودکارش ممنوع می‌ماند)؛ `lonely-dance-lab/muse-real-person-skill` (نامزد موجود)؛ `zhenbai123/muse-skill-manager` (نامزد موجود). دو مورد در انتظار تصمیم صریح کاربر سر جایشان ماندند: `rinke-zk/muse-doctor` و `RunSpaceSoftware/muse-telegram-relay`؛ هیچ‌کدام نصب خودکار نمی‌شوند.

## ردشده‌ها

| مخزن | دلیل رد نصب خودکار | منبع | تاریخ |
|---|---|---|---|
| https://github.com/99apps-id/muse-relay-mcp | Muse شخصی را از راه MCP و SSH یا Tailscale در معرض ایجنت‌های دیگر می‌گذارد؛ فقط با تصمیم صریح و جداگانه‌ی کاربر | جستجوی X در 2026-12-27 | 2026-12-27 |
| https://github.com/Aenvo/MuseLink | دسترسی خواندن و نوشتن فایل‌های محلی؛ فقط با تصمیم صریح و جداگانه‌ی کاربر | جستجوی X در 2026-12-27 | 2026-12-27 |

| https://github.com/tugcantopaloglu/godot-mcp | [سه‌بعدی و Space] MCP کنترل Godot و اجرای محلی؛ نصب خودکار ممنوع، فقط با تصمیم صریح و بررسی کامل کد | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/ahujasid/mcp-for-blender | [سه‌بعدی و Space] MCP کنترل Blender و اجرای اسکریپت محلی؛ در ۵ پست تکرار شد؛ نصب خودکار ممنوع، فقط با تصمیم صریح و بررسی کامل کد | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/googlecolab/google-colab-cli | [اتوماسیون و زمان‌بندی] GPU رایگان Colab با ورود و OAuth گوگل؛ ریسک محدودیت حساب و ناسازگاری با شرایط Colab؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/ChromeDevTools/chrome-devtools-mcp | [طراحی و سایت] MCP رسمی Chrome برای کنترل مرورگر واقعی شامل نشست‌های واردشده؛ با مرورگر فعلی Muse هم‌پوشانی و ریسک نشست دارد؛ نصب خودکار ممنوع، فقط با تصمیم صریح | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/crispens/fanqiecli | [تحقیق و خواندن وب/X] دانلود رمان Fanqie؛ ریسک کپی‌رایت و احتمال نیاز به حساب و کوکی؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/PycKamil/skyfall | [اتوماسیون و زمان‌بندی] کنترل کامپیوتر محلی؛ سطح دسترسی بسیار بالا؛ نصب خودکار ممنوع، فقط با تصمیم صریح | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/yetone/alma | [اتوماسیون و زمان‌بندی] کنترل موبایل با چند ایجنت؛ سطح دسترسی بسیار بالا؛ نصب خودکار ممنوع، فقط با تصمیم صریح | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/scenario-labs/blender-plugin | [سه‌بعدی و Space] پلاگین Blender با حساب و کلید API و رابط MCP؛ نصب خودکار ممنوع، کلید هرگز در چت یا کد نمی‌آید | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/debpalash/VoiceStudio | [ویدیو و محتوا] کلون صدا و استودیوی TTS محلی با سرویس MCP و دانلود مدل سنگین؛ بدون سازوکار رضایت صاحب صدا؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/jamiepine/voicebox | [ویدیو و محتوا] استودیوی صدای دسکتاپ با کلون صدا و MCP بومی و دانلود مدل؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/fishaudio/fish-speech | [ویدیو و محتوا] کلون صدای چندزبانه با دانلود مدل سنگین؛ پشتیبانی فارسی نامشخص؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/resemble-ai/chatterbox | [ویدیو و محتوا] TTS و کلون صدا با دانلود مدل؛ پشتیبانی فارسی نامشخص؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/index-tts/index-tts | [ویدیو و محتوا] کلون صدای صفرنمونه با دانلود مدل سنگین؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/FunAudioLLM/CosyVoice | [ویدیو و محتوا] کلون صدای صفرنمونه‌ی علی‌بابا با دانلود مدل سنگین؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/google/GNM | [سه‌بعدی و Space] عکس و ویدیو به سر سه‌بعدی با داده‌ی چهره و دانلود مدل؛ ریسک حریم خصوصی و بیومتریک؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/directed-games/charbaby | [سه‌بعدی و Space] عکس به کاراکتر کامل با مدل سنگین و داده‌ی چهره؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/nv-tlabs/kimodo | [سه‌بعدی و Space] مدل NVIDIA تبدیل متن حرکت به انیمیشن با دانلود وزن مدل؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/CoplayDev/unity-mcp | [سه‌بعدی و Space] MCP کنترل ادیتور Unity و اجرای محلی؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/princeton-vl/infinigen | [سه‌بعدی و Space] تولید جهان سه‌بعدی سنگین با دانلود و منابع بالا؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/microsoft/TRELLIS.2 | [سه‌بعدی و Space] عکس به سه‌بعدی مایکروسافت با دانلود وزن مدل و GPU سنگین؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/VAST-AI-Research/UniRig | [سه‌بعدی و Space] ریگینگ خودکار با مدل سنگین و دانلود وزن؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/Tencent-Hunyuan/HY-Motion-1.0 | [سه‌بعدی و Space] مدل حرکت Tencent با دانلود وزن و GPU سنگین؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/ACE-Music/ACE-Step-1.5 | [ویدیو و محتوا] مدل آهنگسازی با دانلود وزن و GPU سنگین؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley | [ویدیو و محتوا] مدل افکت صدای ویدیو با دانلود وزن سنگین؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/ramenvr/autopilot | [اتوماسیون و زمان‌بندی] پلی‌تستر خودکار با اتوماسیون و کنترل ورودی؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/microsoft/MoGe | [سه‌بعدی و Space] مدل هندسه و زاویه‌ی دوربین با دانلود وزن؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/facebookresearch/sam-3d-objects | [سه‌بعدی و Space] مدل پژوهشی ساخت اشیای سه‌بعدی با دانلود وزن و محدودیت مجوز احتمالی؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/hkchengrex/MMAudio | [ویدیو و محتوا] مدل صدای ویدیو با دانلود وزن سنگین؛ نصب خودکار ممنوع | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/anhao/ai-pose-gallery-zh | [ویدیو و محتوا] گالری پوز و لباس با MCP ریموت ناشناس بدون حساب و کلید؛ اتصال سرور ریموت شخص ثالث به ایجنت ممنوع است و حقوق تصاویر نامشخص است؛ فقط مرور دستی گالری در صورت نیاز | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| https://github.com/OpenBMB/VoxCPM | [ویدیو و محتوا] TTS و کلون صدا با دانلود وزن مدل؛ پشتیبانی فارسی و مجوز و سازوکار رضایت صاحب صدا نامشخص؛ نصب خودکار ممنوع، فقط بررسی مشخصات ریپو | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |
| فایل‌های دیزاین برند tivollem — http://tivollem.com/res/eacune9?src=xc&p=px4321 | [طراحی و سایت] لینک واسط و ردیابی‌دار به‌جای ریپوی اصلی و ریسک تقلید برند؛ از این لینک چیزی دانلود نمی‌شود و فقط ایده‌ی فایل دیزاین‌سیستم نگه داشته شد | پست‌های X ارسالی کاربر 2026-12-29 | 2026-12-29 |

| https://github.com/github/github-mcp-server | [توسعه و گیت‌هاب] سرور MCP رسمی گیت‌هاب با توکن و دسترسی به حساب؛ نصب خودکار ممنوع، فقط با تصمیم صریح کاربر | پست Layton_Gott در X | 2026-12-30 |
| https://github.com/upstash/context7 | [تحقیق و خواندن وب/X] سرویس MCP مستندات با نیاز احتمالی به حساب و کلید؛ نصب خودکار ممنوع | پست Layton_Gott در X | 2026-12-30 |

| https://github.com/dylanma8232-art/Daming-OS | [مدیریت اسکیل و حافظه] سیستم حافظه محلی ۱۱ مگابایتی با سرور MCP و هوک و گردش‌کار خودکار؛ سطح دسترسی و نگهداری بالا و هم‌پوشانی با حافظه داخلی و muse_active_learning؛ نصب خودکار ممنوع، فقط با تصمیم صریح و وتینگ کامل کد | پست Diko6677 در X | 2026-12-31 |

## گزارش جستجوها

| تاریخ و ساعت تهران | نتیجه |
|---|---|
| 2026-12-27 | راه‌اندازی فهرست و جستجوی هر ۶ ساعت. پست AylaHusnah بررسی شد؛ هر ۶ اسکیلش قبلاً نصب شده بودند و مورد جدیدی نداشت. |
| 2026-12-27 15:50 | جستجوی اولیه‌ی X انجام شد؛ ۲۶ نامزد و ۲ مورد ردشده برای نصب خودکار ثبت شد. cloudflare/skills رسمی و muse-doctor اولویت بررسی بعدی‌اند و هنوز نصب نشده‌اند. |
| 2026-12-27 19:47 | شش جستجو (muse skill github، agent skills SKILL.md github، muse اسکیل گیت‌هاب، github actions skill، cloudflare worker skill، golang agent skill). جستجوی golang به خطای 503 و چند مسیر به سقف نرخ 429 خوردند و همان مسیرها متوقف شدند. ۴۸ نامزد تازه ثبت شد؛ کتابخانه‌های غیراسکیلی و نتایج نامرتبط فارسی ثبت نشدند. سه اسکیل رسمی cloudflare/skills پس از خواندن کامل و بررسی امنیتی نصب شدند. |
| 2026-12-28 02:51 | شش جستجوی معمول انجام شد. جستجوی muse skill github و muse اسکیل گیت‌هاب نتیجه دادند و همه‌ی مخزن‌هایشان از قبل در فهرست بودند؛ چهار جستجوی دیگر به سقف نرخ 429 و خطای 503 خوردند و همان مسیرها متوقف شدند. مخزن تازه‌ای پیدا و چیزی نصب نشد. بررسی نصب muse-doctor به‌خاطر هشدار بررسی ریسک اجرای سیستم متوقف شد و در نامزدها ماند. |
| 2026-12-28 07:50 | شش جستجوی معمول انجام شد. muse skill github و github actions skill نتیجه دادند؛ بقیه به سقف نرخ 429 و خطای 503 خوردند و همان مسیرها متوقف شدند. یک نامزد تازه (warpdotdev/common-skills) ثبت شد؛ کتابخانه‌های غیراسکیلی ثبت نشدند و چیزی نصب نشد. |
| 2026-12-28 13:47 | شش جستجوی معمول انجام شد. muse skill github و agent skills SKILL.md github به انسداد کانال‌های جستجو (429 و 503) خوردند و متوقف شدند؛ چهار جستجوی دیگر نتیجه دادند. مخزن تازه‌ی eduardo-sl/go-agent-skills پیدا شد؛ پس از خواندن کامل دو اسکیل غیرتکراری‌اش (go_dependency_audit و go_security_audit، MIT، بدون اسکریپت) نصب و در جستجوی اسکیل تأیید شدند و بقیه‌ی ۳۳ اسکیلش به‌خاطر هم‌پوشانی با go_pro نصب نشدند. اسکیل مهاجرت به Cloudflare از dani_avila7 و NVIDIA SkillSpector لینک مخزن گیت‌هاب در پست نداشتند و ثبت نشدند. |
| 2026-12-28 19:47 | شش جستجوی معمول انجام شد. پنج جستجو نتیجه دادند؛ جستجوی golang agent skill به خطای 503 خورد و متوقف شد و در همه‌ی جستجوها مسیرهای tavily و exa به سقف نرخ 429 خوردند. چهار نامزد تازه (lonely-dance-lab/muse-real-person-skill، jacobwell/muse-skills، jdtimothy/muse-charm-apps-demo و openai/plugins) ثبت شدند؛ هیچ‌کدام نیاز فوری و غیرتکراری برای نصب خودکار نداشتند و چیزی نصب نشد. cloudflare/cloudflare-os پلتفرم غیراسکیلی بود و ثبت نشد. |
| 2026-12-29 01:47 | شش جستجوی معمول انجام شد. muse skill github (۱۰ پست) و github actions skill (۱ پست بدون لینک مخزن) نتیجه دادند؛ چهار جستجوی دیگر به سقف نرخ 429 و خطای 503 خوردند و همان مسیرها متوقف شدند و در همه‌ی جستجوها مسیرهای tavily و exa به 429 خوردند. یک نامزد تازه (RunSpaceSoftware/muse-telegram-relay، رله‌ی ربات تلگرام به Muse) ثبت شد؛ به‌خاطر توکن ربات، سرویس systemd و کانال بیرونی نصب خودکار نشد و فقط با تصمیم صریح کاربر بررسی می‌شود. بقیه‌ی مخزن‌ها از قبل در فهرست بودند و چیزی نصب نشد. |
| 2026-12-29 07:47 | شش جستجوی معمول انجام شد. muse skill github (۱۰ پست)، agent skills SKILL.md github (۹ پست) و github actions skill (۱ پست بدون لینک مخزن) نتیجه دادند؛ سه جستجوی دیگر (muse اسکیل گیت‌هاب، cloudflare worker skill، golang agent skill) به انسداد همه‌ی کانال‌های جستجو خوردند و همان مسیرها متوقف شدند و در جستجوهای موفق هم مسیرهای tavily و exa به سقف نرخ 429 خوردند. همه‌ی مخزن‌های پیدا شده از قبل در فهرست بودند؛ مخزن تازه‌ای ثبت و چیزی نصب نشد. |
| 2026-12-29 13:47 | شش جستجوی معمول انجام شد. muse skill github (۱۰ پست) و github actions skill (۹ پست، بدون لینک مخزن) نتیجه دادند؛ چهار جستجوی دیگر (agent skills SKILL.md github، muse اسکیل گیت‌هاب، cloudflare worker skill، golang agent skill) به انسداد همه‌ی کانال‌های جستجو خوردند و همان مسیرها متوقف شدند و در جستجوهای موفق هم مسیرهای tavily و exa به سقف نرخ 429 خوردند. همه‌ی مخزن‌های اسکیلی پیدا شده از قبل در فهرست بودند (remotion-dev/remotion مخزن اصلی فریم‌ورک است، نه اسکیل، و ثبت نشد؛ اسکیلش remotion-dev/skills قبلاً نصب شده)؛ مخزن تازه‌ای ثبت و چیزی نصب نشد. |
| 2026-12-29 | دسته‌ی ۲۷ پست X ارسالی کاربر به‌همراه پست HelloLillli بررسی و در SAVED-LINKS.md مخزن muse-skills ذخیره شد. 100 نامزد تازه و 31 مورد ردشده برای نصب خودکار (MCP ریموت و کنترل کامپیوتر و مرورگر و Blender و Unity و Godot، کلون صدا و تعویض چهره بدون سازوکار رضایت، حساب و پرداخت و کلید API، دانلود مدل سنگین) ثبت شد؛ 11 مخزن تکراریِ نصب‌شده یا نامزد موجود دوباره ثبت نشد. چیزی نصب نشد. طبقه‌بندی کامل در CATEGORIES.md همان مخزن است. |
| 2026-12-29 19:47 | شش جستجوی معمول انجام شد. github actions skill (۱۰ پست) و cloudflare worker skill (۷ پست) نتیجه دادند؛ چهار جستجوی دیگر (muse skill github، agent skills SKILL.md github، muse اسکیل گیت‌هاب، golang agent skill) به انسداد همه‌ی کانال‌های جستجو خوردند و همان مسیرها متوقف شدند و در جستجوهای موفق هم مسیرهای tavily و exa به سقف نرخ 429 خوردند. تنها مخزن گیت‌هاب در پست‌ها cloudflare/cloudflare-os بود که پلتفرم غیراسکیلی است و قبلاً هم ثبت نشده بود؛ بقیه‌ی پست‌ها لینک مخزن اسکیل تازه‌ای نداشتند (warpdotdev/common-skills از قبل در نامزدها بود). مخزن تازه‌ای ثبت و چیزی نصب نشد. |
| 2026-12-30 01:47 | شش جستجوی معمول انجام شد و هر شش نتیجه دادند (muse skill github: ۳۵ پست، agent skills SKILL.md github: ۲۴ پست، muse اسکیل گیت‌هاب: ۱ پست، github actions skill: ۱۸ پست، cloudflare worker skill: ۷ پست، golang agent skill: ۳ پست)؛ مسیرهای tavily و exa در همه‌ی جستجوها به سقف نرخ 429 خوردند و مسیر you ناموفق بود. بررسی امنیتی سیستم روی محتوای پست‌های برگشتی هشدار داد، پس در این اجرا هیچ مخزن تازه‌ای دانلود، بررسی یا نصب نشد و ثبت نامزدهای تازه به اجرای بعدی موکول شد. |
| 2026-12-30 07:47 | شش جستجوی معمول انجام شد و هر شش نتیجه دادند (muse skill github: ۲۰ پست، agent skills SKILL.md github: ۹ پست، muse اسکیل گیت‌هاب: ۱ پست، github actions skill: ۹ پست، cloudflare worker skill: ۷ پست، golang agent skill: ۴ پست)؛ مسیرهای tavily و exa در همه‌ی جستجوها به سقف نرخ 429 خوردند، مسیر you ناموفق بود و ddg در چند جستجو پاسخ 202 داد. ۱۴ نامزد تازه و ۲ مورد ردشده برای نصب خودکار (github/github-mcp-server و upstash/context7، هر دو MCP و نیازمند حساب یا توکن) ثبت شد؛ مخزن‌های اصلی فریم‌ورک و کتابخانه‌های نامرتبط در فهرست‌های بلند پست‌ها (مثل blender/blender و FFmpeg/FFmpeg) اسکیل نیستند و ثبت نشدند. هیچ‌کدام نیاز فوری و غیرتکراریِ بررسی‌شده برای نصب خودکار نداشتند و چیزی نصب نشد. |
| 2026-12-30 13:47 | شش جستجوی معمول انجام شد و هر شش نتیجه دادند (muse skill github: ۱۰ پست، agent skills SKILL.md github: ۹ پست، muse اسکیل گیت‌هاب: ۱ پست، github actions skill: ۹ پست، cloudflare worker skill: ۷ پست، golang agent skill: ۴ پست)؛ مسیرهای tavily و exa در همه‌ی جستجوها به سقف نرخ 429 خوردند، مسیر you با 403 ناموفق بود و ddg چالش ربات و پاسخ 202 داد. یک نامزد تازه (elayadesign/ai-design-skills) ثبت شد و به‌خاطر هم‌پوشانی با اسکیل‌های طراحی موجود نصب نشد. بقیه‌ی مخزن‌های اسکیلی از قبل در فهرست بودند؛ cloudflare/cloudflare-os پلتفرم غیراسکیلی است و ثبت نشد، اسکیل مهاجرت Cloudflare از dani_avila7 و پست mayorxbt لینک مخزن گیت‌هاب نداشتند و ثبت نشدند. چیزی نصب نشد. |
| 2026-12-30 19:47 | شش جستجوی معمول با xkit انجام شد و هر شش به انسداد همه‌ی کانال‌های جستجو خوردند (tavily و exa سقف نرخ 429، you پاسخ 403، ddg چالش ربات، nitter خالی و fxembed خطای 503) و همان مسیرها متوقف شدند. مسیر جایگزین جستجوی وب با site:x.com برای دو کوئری هم نتیجه‌ای نداشت. پستی خوانده نشد، مخزن تازه‌ای ثبت و چیزی نصب نشد؛ جستجو در اجرای بعدی دوباره انجام می‌شود. |
| 2026-12-31 01:47 | شش جستجوی معمول با xkit انجام شد و هر شش نتیجه دادند (muse skill github: ۱۰ پست، agent skills SKILL.md github: ۹ پست، muse اسکیل گیت‌هاب: ۸ پست، github actions skill: ۱۸ پست، cloudflare worker skill: ۷ پست، golang agent skill: ۱۴ پست)؛ مسیرهای tavily و exa در همه‌ی جستجوها به سقف نرخ 429 خوردند و مسیر you ناموفق بود. یک اسکیل تازه نصب شد: 0xaasis/rinse-my-skill (اسکنر ایستای امنیت اسکیل، MIT، کامیت c656a86) پس از خواندن کامل اسکریپتش به‌صورت rinse_my_skill نصب و با اسکیل نمونه‌ی تمیز (امتیاز ۱۰۰) و جستجوی اسکیل تأیید شد. چهار نامزد تازه ثبت شد (samber/cc-skills-golang به‌خاطر هم‌پوشانی با اسکیل‌های Go موجود نصب نشد، دو اسکیل یوتیوب Jakeschincariol و KuangshiAi/SciVisAgentSkills برای هنگام نیاز). فهرست بلند Layton_Gott بیشتر فریم‌ورک و ابزار غیراسکیلی بود و ثبت نشد؛ cloudflare/cloudflare-os پلتفرم غیراسکیلی است و ثبت نشد. |
| 2026-12-31 07:47 | شش جستجوی معمول با xkit انجام شد. پنج جستجو نتیجه دادند (muse skill github: ۱۰ پست، agent skills SKILL.md github: ۹ پست، github actions skill: ۱ پست بدون لینک مخزن، cloudflare worker skill: ۸ پست، golang agent skill: ۴ پست)؛ جستجوی muse اسکیل گیت‌هاب به انسداد همه‌ی کانال‌های جستجو خورد و همان مسیر متوقف شد و در جستجوهای موفق هم مسیرهای tavily و exa به سقف نرخ 429 و you به 403 خوردند. یک نامزد تازه (Dicklesworthstone/flywheel_tools_assembler، ابزار اسمبلر پورت کم‌سطح ابزارهای ایجنت؛ خود مخزن اسکیل نیست) ثبت شد و نصب نشد. بقیه‌ی مخزن‌های اسکیلی از قبل در فهرست بودند؛ فهرست بلند Layton_Gott بیشتر فریم‌ورک و ابزار غیراسکیلی بود و ثبت نشد و cloudflare/cloudflare-os پلتفرم غیراسکیلی است. چیزی نصب نشد. |
| 2026-12-31 13:47 | شش جستجوی معمول با xkit انجام شد. پنج جستجو (muse skill github، agent skills SKILL.md github، muse اسکیل گیت‌هاب، cloudflare worker skill، golang agent skill) به انسداد همه‌ی کانال‌های جستجو خوردند (tavily و exa سقف نرخ 429، you پاسخ 403، ddg چالش ربات یا خطای اتصال، nitter خالی، fxembed خطای 503) و همان مسیرها متوقف شدند؛ جستجوی github actions skill فقط یک پست (Tugrul_Guner، درباره‌ی اسکیل‌های Docker و Database و GitHub Actions برای NousResearch) بدون لینک مخزن گیت‌هاب برگرداند و ثبت نشد. مسیر جایگزین جستجوی وب با site:x.com برای دو کوئری هم نتیجه‌ای نداشت. مخزن تازه‌ای ثبت و چیزی نصب نشد؛ جستجو در اجرای بعدی دوباره انجام می‌شود. |
| 2026-12-31 19:47 | شش جستجوی معمول با xkit انجام شد. جستجوی muse skill github نتیجه داد (۱۰ پست)؛ پنج جستجوی دیگر (agent skills SKILL.md github، muse اسکیل گیت‌هاب، github actions skill، cloudflare worker skill، golang agent skill) به انسداد همه‌ی کانال‌های جستجو خوردند (tavily و exa سقف نرخ 429، you پاسخ 403، ddg چالش ربات، nitter خالی، fxembed خطای 503) و همان مسیرها متوقف شدند. یک نامزد تازه (Jani-shiv/awesome-muse-skills، کتابخانه‌ی ۴۴ اسکیل متنی MIT) ثبت شد و به‌خاطر هم‌پوشانی با اسکیل‌های داخلی و نصب‌شده نصب نشد. بقیه‌ی مخزن‌های اسکیلی از قبل در فهرست بودند. چیزی نصب نشد. |
| 2027-01-01 01:47 | شش جستجوی معمول با xkit انجام شد و هر شش نتیجه دادند (muse skill github: ۱۰ پست، agent skills SKILL.md github: ۹ پست، muse اسکیل گیت‌هاب: ۲ پست، github actions skill: ۹ پست، cloudflare worker skill: ۸ پست، golang agent skill: ۴ پست)؛ مسیرهای tavily و exa در همه‌ی جستجوها به سقف نرخ 429 خوردند، you ناموفق بود و ddg پاسخ 202 داد. یک نامزد تازه (nyosegawa/muse-talk، اسکیل ویدیویی) ثبت شد و بدون بررسی کامل و نیاز فوری نصب نشد. بقیه‌ی مخزن‌های اسکیلی از قبل در فهرست بودند؛ cloudflare/cloudflare-os پلتفرم غیراسکیلی و فهرست بلند Layton_Gott بیشتر فریم‌ورک و ابزار غیراسکیلی بود و ثبت نشدند. چیزی نصب نشد. |
| 2027-01-01 07:47 | شش جستجوی معمول با xkit انجام شد و هر شش نتیجه دادند (muse skill github: ۲۰ پست، agent skills SKILL.md github: ۱۷ پست، muse اسکیل گیت‌هاب: ۲ پست، github actions skill: ۹ پست، cloudflare worker skill: ۶ پست، golang agent skill: ۴ پست)؛ مسیرهای tavily و exa در همه‌ی جستجوها به سقف نرخ 429 خوردند، you با 403 ناموفق بود و ddg در چند جستجو پاسخ 202 داد. بررسی امنیتی سیستم روی محتوای پست‌های برگشتی هشدار داد، پس در این اجرا هیچ مخزن تازه‌ای دانلود، بررسی یا نصب نشد و ثبت نامزدهای تازه به اجرای بعدی موکول شد. بیشتر مخزن‌های دیده‌شده از قبل در فهرست بودند یا فریم‌ورک و ابزار غیراسکیلی در فهرست‌های بلند بودند. |
| 2027-01-01 13:47 | شش جستجوی معمول با xkit انجام شد. چهار جستجو (muse skill github، agent skills SKILL.md github، muse اسکیل گیت‌هاب، cloudflare worker skill) به انسداد همه‌ی کانال‌های جستجو خوردند (tavily و exa سقف نرخ 429، you پاسخ 403، ddg چالش ربات، nitter خالی، fxembed خطای 503) و همان مسیرها متوقف شدند؛ github actions skill فقط یک پست تکراری Tugrul_Guner بدون لینک مخزن و golang agent skill پانزده پست عمدتاً نامرتبط از جستجوی تجزیه‌شده‌ی nitter برگرداند که هیچ مخزن اسکیل تازه‌ای نداشتند (اشاره به NVIDIA SkillSpector بدون لینک مخزن بود، مثل قبل). مسیر جایگزین جستجوی وب با site:x.com برای دو کوئری هم نتیجه‌ای نداشت. مخزن تازه‌ای ثبت و چیزی نصب نشد؛ جستجو در اجرای بعدی دوباره انجام می‌شود. |
| 2027-01-01 19:47 | شش جستجوی معمول با xkit انجام شد. چهار جستجو نتیجه دادند (muse skill github: ۱۰ پست، muse اسکیل گیت‌هاب: ۲ پست، github actions skill: ۱ پست تکراری Tugrul_Guner بدون لینک مخزن، cloudflare worker skill: ۷ پست)؛ دو جستجو (agent skills SKILL.md github و golang agent skill) به انسداد همه‌ی کانال‌های جستجو خوردند و همان مسیرها متوقف شدند و در جستجوهای موفق هم مسیرهای tavily و exa به سقف نرخ 429 و you به 403 خوردند. چهار نامزد تازه از فهرست کتابخانه‌های رسمی yurshevv ثبت شد (anthropics/knowledge-work-plugins و NVIDIA/skills و microsoft/skills کاتالوگ رسمی‌اند و یکجا نصب نمی‌شوند؛ awslabs/cli-agent-orchestrator ابزار اجرای ایجنت‌های دیگر است و نصب خودکارش ممنوع است). بقیه‌ی مخزن‌های اسکیلی از قبل در فهرست بودند؛ cloudflare/cloudflare-os پلتفرم غیراسکیلی است و ثبت نشد. چیزی نصب نشد. |
| 2027-01-02 01:47 | شش جستجوی معمول با xkit انجام شد. سه جستجو نتیجه دادند (muse skill github: ۱۰ پست، github actions skill: ۱ پست تکراری Tugrul_Guner بدون لینک مخزن، golang agent skill: ۴ پست)؛ سه جستجو (agent skills SKILL.md github، muse اسکیل گیت‌هاب، cloudflare worker skill) به انسداد همه‌ی کانال‌های جستجو خوردند (tavily و exa سقف نرخ 429، you پاسخ 403، ddg چالش ربات، nitter خالی، fxembed خطای 503) و همان مسیرها متوقف شدند و در جستجوهای موفق هم مسیرهای tavily و exa به سقف نرخ 429 و you به 403 خوردند. مسیر جایگزین جستجوی وب با site:x.com برای دو کوئری هم نتیجه‌ای نداشت. همه‌ی مخزن‌های اسکیلی پیدا شده از قبل در فهرست بودند؛ ۳۲ مخزن تازه فقط فریم‌ورک و ابزار غیراسکیلی در فهرست بلند Layton_Gott بودند و طبق رویه‌ی قبلی ثبت نشدند. مخزن تازه‌ای ثبت و چیزی نصب نشد. |
