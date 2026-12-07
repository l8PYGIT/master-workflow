<div dir="rtl">

<p align="center">
  <img src="./assets/banner.jpg" alt="Master Workflow — هماهنگ‌کننده ارشد اسکیل‌ها و MCPها" width="100%" />
</p>

<p align="center">
  <a href="./README.md">English README</a> •
  <a href="#نصب">نصب سریع</a> •
  <a href="#چرخه-۵-فازی">چرخه ۵ فازی</a> •
  <a href="#نمونه-پرامپت‌ها">نمونه پرامپت‌ها</a>
</p>

# Master Workflow — هماهنگ‌کننده ارشد ایجنت برنامه‌نویسی

وقتی مجموعه‌ای از اسکیل‌ها و سرورهای MCP (مثل `Superpowers`، `Ponytail`، `Context7`، `Serena`، `Sequential Thinking`، `Memory`، `Fetch`، `RTK`، `OpenSpec`، `Beads`، `UI/UX Pro Max`، `Emil Design Engineering`، `Chrome DevTools` و `Caveman`) نصب دارید، صدا زدن دستی تک‌تک آن‌ها در شروع هر پروژه سخت و زمان‌بر است.

**Master Workflow** یک پلاگین سبک برای **Google Antigravity** (و سایر ایجنت‌های سازگار با `SKILL.md` و `AGENTS.md`) است که به ایجنت نقش **برنامه‌نویس ارشد (Senior / Principal Software Engineer)** می‌دهد و در هر فاز فقط ابزارها و MCPهای مرتبط با همان مرحله را به‌صورت خودکار هماهنگ می‌کند.

---

## ویژگی‌های کلیدی

- **ذهنیت مهندس ارشد:** مالکیت کامل روی معماری، امنیت، trade-offها، حالات مرزی (edge cases) و کیفیت کد — به جای کد زدن عجولانه و حدسی.
- **پیشنهاد هوشمند `/teamwork`:** روی پروژه‌های بزرگ، چندماژوله یا فول‌استک قبل از شروع کار تک‌نفره، استفاده از `/teamwork` (و در جای مناسب `/plan`، `/grill-me`، `/boost` و `/goal`) را پیشنهاد می‌دهد.
- **صرفه‌جویی در توکن:** استفاده از `Serena` برای ناوبری نمادی، `RTK` برای فشرده‌سازی لاگ‌های ترمینال، `Ponytail` برای جلوگیری از اضافه-کدنویسی و رد کردن خودکار ابزارهای بی‌ربط (مثلاً ابزارهای UI روی پروژه‌های صرفاً بک‌اند).
- **UI/UX حرفه‌ای و سازگار با فارسی (RTL):** ترکیب `Modern Web Guidance` + `UI/UX Pro Max` (با `--rtl` خودکار) + مجموعه ۲۱ اسکیلی `Emil Design Engineering` + بررسی واقعی در `Chrome DevTools`.
- **تأیید واقعی قبل از تحویل:** بدون اجرای واقعی بیلد، تست و بررسی خروجی، ادعای «تمام شد» نمی‌کند.

---

## چرخه ۵ فازی

1. **فاز ۰ — ارزیابی مقیاس و حافظه:** بررسی نیاز به `/teamwork`، بازیابی حافظه با `memory-graph`، بررسی تسک‌ها در `beads`، ناوبری نمادی با `serena` و فشرده‌سازی ترمینال با `rtk`.
2. **فاز ۱ — تفکر، طراحی و مستندات:** تحلیل عمیق با `sequential-thinking` و `brainstorming`، خواندن آخرین مستندات از `context7` و `web-fetch`، و تدوین پلن با `writing-plans` یا `openspec`.
3. **فاز ۲ — طراحی UI/UX و انیمیشن (فقط در پروژه‌های وب/UI):** استانداردهای `modern-web-guidance`، طراحی سیستم با `ui-ux-pro-max` و پولیش تعامل‌ها و انیمیشن‌ها با `emil` (`pick-ui-library`، `emil-design-eng`، `animate`، `choreograph`، `gestures`).
4. **فاز ۳ — پیاده‌سازی تمیز و کم‌حجم:** کد مینیمال و YAGNI با `ponytail` همراه با تست‌نویسی `test-driven-development`.
5. **فاز ۴ — دیباگ، استرس‌تست و تحویل:** دیباگ ریشه‌ای با `systematic-debugging`، بررسی مرورگر با `chrome-devtools` و `break-ui` / `mobile-native` / `fix-layout-shift`، تأیید نهایی با `verification-before-completion` و ذخیره تصمیم‌های کلیدی در `memory-graph`.

---

## نصب

### نصب سراسری در Google Antigravity

```bash
git clone https://github.com/l8PYGIT/master-workflow.git ~/.gemini/config/plugins/master-workflow
```

پلاگین به‌صورت خودکار شناسایی و فعال می‌شود و از پیام بعدی می‌توانید مستقیم از آن استفاده کنید یا از بخش **Customizations** روشن/خاموشش کنید.

---

## نمونه پرامپت‌ها

**شروع پروژه جدید:**
> «یک داشبورد مدیریت تسک فارسی (RTL) با Next.js و Tailwind و API بک‌اند بساز با احراز هویت و نمودار پیشرفت.»

**ریویو و ممیزی کد از قبل نوشته‌شده (اول فقط گزارش):**
> «این پروژه رو مثل یه برنامه‌نویس ارشد ریویو و ممیزی کن (فعلاً فقط گزارش بده و کدی عوض نکن): باگ‌ها، مشکلات امنیتی، گلوگاه‌های پرفورمنس، کدهای اضافی و بخش‌های بدون تست رو اولویت‌بندی کن.»

**فراخوانی مستقیم:**
```text
/master-workflow
```

---

## مجوز

منتشرشده تحت مجوز [MIT](./LICENSE).

</div>
