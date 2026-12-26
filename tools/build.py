"""Writes index.html, thanks.html and the same two under fa/ from page.html, thanks.html and the words below.
Run it after changing any of those:  python tools/build.py"""
import pathlib, re

SITE = "https://mhk75.github.io/warlords-of-alborz-game/"
FILE = "https://github.com/mhk75/warlords-of-alborz-game/releases/latest/download/WarlordsOfAlborz_Setup.exe"
CODE_LOG = r'<code class="path">%USERPROFILE%\AppData\LocalLow\mhk\Warlords of Alborz\Player.log</code>'

EN = dict(
 lang="en", dir="ltr", up="", fa_name="", other="fa/", otherlang="fa", othername="فارسی",
 desc="Raise a small army, lead it across the lands below the Alborz, and fight every battle yourself. Free test version for Windows.",
 n_peoples="Peoples", n_battles="Battles", n_download="Download", n_feedback="Feedback",
 film="Film from the game: two armies meet on a bridge", play="Play film", pause="Pause film",
 lead="Raise a small army, lead it across the map, and fight every battle yourself.",
 get="Download for Windows", comma=",", free="Free test version, <span class=mb>35</span> MB",
 march_h="Start with three farmers and a little gold",
 march_1="Hire soldiers in the villages, take on jobs, sell what you win. Men who come home from battles learn, and a farmer who lives long enough can end up a knight.",
 march_2="The lords do not wait for you. They raid, besiege, go to war and make peace. You win when all six towns are yours, or held by lords who swore to serve you.",
 march_alt="A knight on horseback leads his column over a stone bridge, with an orange banner and a supply wagon behind",
 peoples_h="Three realms and the Wilds",
 peoples_p="Each has its own soldiers, castles and lands. Fight beside them, win over their lords, or take everything they own.",
 human_h="Kingdom of Sepand", human_p="Humans. Solid shields, long bows, and knights once you can pay for them.",
 elf_h="Golshan Concord", elf_p="Elves. Stag riders, witches, and walking trees that grow bigger with every promotion.",
 orc_h="The Khamushan", orc_p="The undead, whose name means the silent ones. You are at war with them from the first day.",
 wild_h="The Untamed Wilds", wild_p="Wolves, giant spiders, gorgons and very angry trees. They have no friends.",
 human_alt="Sepand's soldiers: farmers, archers, knights and riders", elf_alt="Elven soldiers with a stag rider, a witch and two great treants",
 orc_alt="Skeleton warriors in horned helmets, and a bone hound", wild_alt="Two huge treants, wolves, a gorgon and a giant spider",
 line1_alt="Sepand's line walks towards you", line2_alt="The Khamushan's line walks towards you",
 fight_h="Fight in the front rank and command the rest",
 fight_p="Where you meet on the map is where you fight: at a bridge, on a beach, in a dark wood. There is also a quick skirmish, 200 against 200.",
 you_h="You", men_h="Your men", k_left="Left click", k_right="Right click",
 d_attack="attack", d_block="block; just in time, it stuns them", d_dodge="dodge", d_abil="abilities, such as Whirlwind",
 d_who="who listens: all, infantry, archers, cavalry", d_hold="hold here, or follow me", d_charge="charge, or fall back", d_form="line, shield wall, loose or wedge",
 siege_h="Take a castle, then keep it",
 siege_p="Bring ladders, a ram and siege towers, and get your men onto the wall. After that it is yours to defend: put soldiers in it, collect its rent, and ride back when someone comes to take it.",
 siege_alt="A ram at the skull gate of a Khamushan castle, with siege towers on both sides",
 screens_h="What it looks like while you play",
 s_map="The map. Click where you want to go, or ride with the keys.", s_orders="A battle, with your men in a shield wall.",
 s_soldiers="What your soldiers can become.", s_market="The market in a town.", s_realms="Who is at war with whom.", s_help="The help book. Press H at any time.",
 prev="Previous picture", next="Next picture",
 get_h="Download and play", f_version="Version", f_size="<span class=mb>35</span> MB to download, about 140 MB on disk", f_needs="Windows 10 or 11, 64-bit. Nothing else to install.", f_lang="The game is in English",
 st1_h="Download the file and open it", st1_p="If your browser says the file is not often downloaded, choose Keep.",
 st2_h="Windows will warn you", st2_p="It says “Windows protected your PC”, because this is a hobby game and its installer has no paid signature. Click More info, then Run anyway.",
 st3_h="Choose New Campaign, then Train first", st3_p="A short training shows you how to fight. After that the game explains things as you meet them.",
 sum="To be sure you have the real file, compare its SHA-256 checksum:",
 tell_h="Played it? Tell me how it went",
 tell_1="This is a test version, so what annoyed you is as useful as what you liked. Short is fine, and so is Persian or English.",
 tell_2="If something broke, the file Player.log helps a lot. Take it before you start the game again, because every start writes a new one. Paste this into the address bar of a folder to find it:"+CODE_LOG,
 q1="What did you think of it?", q2="What went wrong, or was unclear?", q2_hint="What were you doing when it happened?",
 q3="Would you play it again?", yes="Yes", maybe="Maybe", no="No",
 q4="Your name", optional="optional", q5="Where can I answer you?", q5_hint="email or Telegram, optional",
 q6="Player.log", q6_hint="optional, only the end of it is sent", send="Send feedback",
 off="The form is not connected yet, so nothing was sent.", wait="Sending…", fail="It did not go through. Your words are still here: try again in a minute, or copy them and send them to me yourself.",
 privacy="What you write is sent to me by email, through web3forms.com. Player.log also holds your Windows user name and what graphics card you have.",
 foot_1="Warlords of Alborz is a hobby game by mhk, made with Unity.",
 foot_2='Icons by Lorc, Delapouite and contributors, <a href="https://game-icons.net">game-icons.net</a>, CC BY 3.0. Music played on the FluidR3 soundfont by Frank Wen. All credits come with the game.',
 thanks_t="Thank you", thanks_h="Thank you, it is on its way", thanks_p="Every note helps to make the next version better.", thanks_b="Back to the game",
)

FA = dict(
 lang="fa", dir="rtl", up="../", fa_name='<p class="fa">جنگ‌سالاران البرز</p>', other="../", otherlang="en", othername="English",
 desc="یک لشکر کوچک جمع کن، در سرزمین‌های پای البرز راه بیفت و همهٔ نبردها را خودت بجنگ. نسخهٔ آزمایشی رایگان برای ویندوز.",
 n_peoples="اقوام", n_battles="نبردها", n_download="دانلود", n_feedback="نظر شما",
 film="فیلمی از بازی: دو لشکر روی یک پل به هم می‌رسند", play="پخش فیلم", pause="توقف فیلم",
 lead="یک لشکر کوچک جمع کن، در نقشه راه بیفت و همهٔ نبردها را خودت بجنگ.",
 get="دانلود برای ویندوز", comma="،", free="نسخهٔ آزمایشی رایگان، <span class=mb>۳۵</span> مگابایت",
 march_h="با سه کشاورز و کمی طلا شروع می‌کنی",
 march_1="از روستاها سرباز بگیر، کار قبول کن و غنیمت‌ها را بفروش. سربازهایی که زنده از نبرد برمی‌گردند چیز یاد می‌گیرند و کشاورزی که به‌اندازهٔ کافی دوام بیاورد می‌تواند شوالیه شود.",
 march_2="ارباب‌ها منتظر تو نمی‌مانند. غارت می‌کنند، قلعه محاصره می‌کنند، می‌جنگند و صلح می‌کنند. وقتی برنده‌ای که هر شش شهر مال تو باشد، یا دست ارباب‌هایی که به تو سوگند وفاداری خورده‌اند.",
 march_alt="شوالیه‌ای سوار بر اسب، ستون سربازانش را با پرچم نارنجی و گاری آذوقه از روی پل سنگی رد می‌کند",
 peoples_h="سه پادشاهی و سرزمین‌های وحشی",
 peoples_p="هر کدام سرباز و قلعه و سرزمین خودش را دارد. می‌توانی کنارشان بجنگی، ارباب‌هایشان را به سمت خودت بکشی، یا هر چه دارند بگیری.",
 human_h="پادشاهی سپند", human_p="انسان‌ها. سپرهای محکم، کمان‌های بلند، و شوالیه‌ها، اگر پولش را داشته باشی.",
 elf_h="اتحاد گلشن", elf_p="الف‌ها. گوزن‌سوارها، جادوگرها، و درخت‌های زنده‌ای که با هر ارتقا بزرگ‌تر می‌شوند.",
 orc_h="خاموشان", orc_p="مردگان متحرک. از همان روز اول با تو در جنگ‌اند.",
 wild_h="سرزمین‌های وحشی", wild_p="گرگ، عنکبوت غول‌پیکر، گورگون و درخت‌های خیلی عصبانی. با هیچ‌کس دوست نیستند.",
 human_alt="سربازان سپند: کشاورز، کمان‌دار، شوالیه و سوار", elf_alt="سربازان الف با گوزن‌سوار، جادوگر و دو درخت غول‌پیکر",
 orc_alt="جنگجویان اسکلتی با کلاه‌خود شاخ‌دار و یک سگ استخوانی", wild_alt="دو درخت غول‌پیکر، چند گرگ، یک گورگون و یک عنکبوت بزرگ",
 line1_alt="صف سربازان سپند که به سمت شما می‌آیند", line2_alt="صف خاموشان که به سمت شما می‌آید",
 fight_h="در صف اول بجنگ و به بقیه فرمان بده",
 fight_p="هر جای نقشه که به دشمن برسی، همان‌جا می‌جنگی: کنار پل، روی ساحل، وسط جنگل تاریک. یک نبرد سریع ۲۰۰ به ۲۰۰ هم هست.",
 you_h="خودت", men_h="سربازهایت", k_left="کلیک چپ", k_right="کلیک راست",
 d_attack="حمله", d_block="دفاع؛ اگر درست در لحظهٔ ضربه باشد، دشمن گیج می‌شود", d_dodge="جاخالی", d_abil="توانایی‌ها، مثل ضربهٔ چرخشی",
 d_who="چه کسی گوش کند: همه، پیاده، کمان‌دار، سواره", d_hold="همین‌جا بمانید، یا دنبال من بیایید", d_charge="حمله، یا عقب‌نشینی", d_form="خط، دیوار سپر، باز، یا گوه",
 siege_h="قلعه را بگیر، بعد نگهش دار",
 siege_p="نردبان و دژکوب و برج محاصره ببر و سربازهایت را به بالای دیوار برسان. از آن به بعد دفاع از قلعه با خودت است: داخلش سرباز بگذار، درآمدش را بگیر و هر وقت کسی برای پس گرفتنش آمد، خودت را برسان.",
 siege_alt="دژکوب جلوی دروازهٔ جمجمه‌ای قلعهٔ خاموشان و برج‌های محاصره در دو طرف",
 screens_h="خود بازی این شکلی است",
 s_map="نقشه. هر جا می‌خواهی بروی کلیک کن، یا با کلیدها حرکت کن.", s_orders="یک نبرد؛ سربازها دیوار سپر ساخته‌اند.",
 s_soldiers="سربازهایت به چه چیزی تبدیل می‌شوند.", s_market="بازار یک شهر.", s_realms="چه کسی با چه کسی در جنگ است.", s_help="کتاب راهنما. هر وقت خواستی H را بزن.",
 prev="عکس قبلی", next="عکس بعدی",
 get_h="دانلود و بازی", f_version="نسخهٔ", f_size="<span class=mb>۳۵</span> مگابایت دانلود، حدود ۱۴۰ مگابایت روی دیسک", f_needs="ویندوز ۱۰ یا ۱۱، ۶۴ بیتی. هیچ چیز دیگری لازم نیست نصب کنی.", f_lang="زبان بازی انگلیسی است",
 st1_h="فایل را دانلود و اجرا کن", st1_p="اگر مرورگر گفت این فایل زیاد دانلود نمی‌شود، Keep را بزن.",
 st2_h="ویندوز هشدار می‌دهد", st2_p='پیام <bdi lang="en">“Windows protected your PC”</bdi> را نشان می‌دهد، چون این یک بازی تفننی است و نصب‌کنندهٔ آن امضای دیجیتال پولی ندارد. روی <bdi lang="en">More info</bdi> و بعد <bdi lang="en">Run anyway</bdi> کلیک کن.',
 st3_h='اول <bdi lang="en">New Campaign</bdi> و بعد <bdi lang="en">Train first</bdi> را بزن', st3_p="یک آموزش کوتاه نشان می‌دهد چطور بجنگی. بعد از آن خود بازی هر چیز را وقتی به آن رسیدی توضیح می‌دهد.",
 sum="اگر می‌خواهی مطمئن شوی فایل اصلی را داری، SHA-256 آن را با این مقایسه کن:",
 tell_h="بازی کردی؟ بگو چطور بود",
 tell_1="این نسخهٔ آزمایشی است، پس چیزهایی که اذیتت کرد به‌اندازهٔ چیزهایی که خوشت آمد به درد می‌خورد. کوتاه هم بنویسی خوب است، فارسی یا انگلیسی.",
 tell_2='اگر چیزی خراب شد، فایل <bdi lang="en">Player.log</bdi> خیلی کمک می‌کند. قبل از اجرای دوبارهٔ بازی آن را بردار، چون با هر اجرا از نو نوشته می‌شود. برای پیدا کردنش این را در نوار آدرس یک پوشه بگذار:'+CODE_LOG,
 q1="نظرت دربارهٔ بازی چیست؟", q2="چه چیزی خراب بود یا معلوم نبود؟", q2_hint="وقتی پیش آمد داشتی چه کار می‌کردی؟",
 q3="باز هم بازی می‌کنی؟", yes="بله", maybe="شاید", no="نه",
 q4="اسمت", optional="اختیاری", q5="کجا جوابت را بدهم؟", q5_hint="ایمیل یا تلگرام، اختیاری",
 q6="فایل Player.log", q6_hint="اختیاری، فقط بخش آخرش فرستاده می‌شود", send="فرستادن نظر",
 off="فرم هنوز وصل نشده است، پس چیزی فرستاده نشد.", wait="در حال فرستادن…", fail="فرستاده نشد. نوشته‌ات هنوز همین‌جاست: یک دقیقهٔ دیگر دوباره امتحان کن، یا آن را کپی کن و خودت برایم بفرست.",
 privacy='چیزی که می‌نویسی از طریق <bdi lang="en">web3forms.com</bdi> به ایمیل من فرستاده می‌شود. فایل <bdi lang="en">Player.log</bdi> نام کاربری ویندوز و مدل کارت گرافیکت را هم در خودش دارد.',
 foot_1="Warlords of Alborz یک بازی تفننی از mhk است که با Unity ساخته شده.",
 foot_2='آیکن‌ها از Lorc و Delapouite و دیگران، <a href="https://game-icons.net">game-icons.net</a>، با مجوز CC BY 3.0. موسیقی با ساندفونت FluidR3 از Frank Wen. فهرست کامل همراه بازی است.',
 thanks_t="ممنون", thanks_h="ممنون، نظرت در راه است", thanks_p="هر نظری کمک می‌کند نسخهٔ بعدی بهتر شود.", thanks_b="برگشت به صفحهٔ بازی",
)

here = pathlib.Path(__file__).parent
for words, folder in ((EN, here.parent), (FA, here.parent / "fa")):
    folder.mkdir(exist_ok=True)
    w = dict(words, site=SITE, file=FILE)
    for name, out in (("page.html", "index.html"), ("thanks.html", "thanks.html")):
        text = (here / name).read_text(encoding="utf-8")
        text = re.sub(r"\{(\w+)\}", lambda m: w[m[1]], text)
        (folder / out).write_text(text, encoding="utf-8", newline="\n")
print("done")
