import React, { useState } from 'react'
import { copy, languageOptions, type LanguageCode } from './locales'
import {
  ArrowRight, Bell, CalendarDays, Check, ChevronDown, ChevronRight, CircleHelp,
  Clock3, Flower2, Heart, Home, Languages, Leaf, Menu, Plus, ShieldCheck,
  Sparkles, Stethoscope, Sun, Upload, X, Baby, BookOpen, FileText, UserRound,
  Droplets, Moon, Footprints
} from 'lucide-react'

type Tab = 'Home' | 'My journey' | 'Learn' | 'My records' | 'Profile'

const navItems: { label: Tab; icon: typeof Home }[] = [
  { label: 'Home', icon: Home }, { label: 'My journey', icon: Flower2 },
  { label: 'Learn', icon: BookOpen }, { label: 'My records', icon: FileText },
  { label: 'Profile', icon: UserRound },
]

const lessons = [
  { tag: 'YOUR SECOND TRIMESTER', title: 'A little more about week 24', time: '4 min read', image: 'https://images.unsplash.com/photo-1511895426328-dc8714191300?w=900&q=85', tone: 'sage' },
  { tag: 'NOURISH', title: 'Everyday nourishment, the Indian way', time: '6 min read', image: 'https://images.unsplash.com/photo-1490645935967-10de6ba17061?w=900&q=85', tone: 'peach' },
  { tag: 'WELLBEING', title: 'Making space for a slower day', time: '3 min read', image: 'https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=900&q=85', tone: 'lavender' },
]

function App() {
  const [entered, setEntered] = useState(false)
  const [active, setActive] = useState<Tab>('Home')
  const [menuOpen, setMenuOpen] = useState(false)
  const [language, setLanguage] = useState<LanguageCode>('en')
  const words = copy[language] ?? copy.en
  const [reminderOpen, setReminderOpen] = useState(false)
  const [reminders, setReminders] = useState(['Antenatal appointment · Friday, 10:30 AM'])
  const [reminderText, setReminderText] = useState('')
  const [toast, setToast] = useState('')
  const [completed, setCompleted] = useState<string[]>(['Drink a glass of water'])

  const notify = (message: string) => { setToast(message); window.setTimeout(() => setToast(''), 2600) }
  const chooseTab = (tab: Tab) => { setActive(tab); setMenuOpen(false) }
  const toggleTask = (task: string) => setCompleted(current => current.includes(task) ? current.filter(x => x !== task) : [...current, task])

  if (!entered) return <LandingPage onEnter={() => setEntered(true)} />

  return (
    <div className="min-h-screen bg-[#f8f5ef] text-[#393b31]">
      <header className="sticky top-0 z-40 border-b border-[#e9e4da] bg-[#f8f5ef]/85 backdrop-blur-xl">
        <div className="mx-auto flex h-[76px] max-w-[1440px] items-center justify-between px-5 md:px-10">
          <button onClick={() => chooseTab('Home')} className="flex items-center gap-3" aria-label="Suhaya home">
            <span className="brand-mark"><Flower2 size={22} strokeWidth={1.5}/></span>
            <span className="font-display text-[29px] tracking-[-.045em]">suhaya<span className="text-[#c98270]">.</span></span>
          </button>
          <nav className="hidden items-center gap-1 rounded-full border border-white/70 bg-white/60 p-1.5 shadow-[0_8px_28px_rgba(67,60,47,.06)] lg:flex" aria-label="Main navigation">
            {navItems.map(({label}) => <button key={label} onClick={() => chooseTab(label)} className={`nav-pill ${active === label ? 'nav-pill-active' : ''}`}>{words.nav[label]}</button>)}
          </nav>
          <div className="flex items-center gap-2">
            <label className="hidden items-center gap-2 rounded-full border border-[#e7e1d7] bg-white/65 px-3 py-2 text-xs text-[#696b60] sm:flex">
              <Languages size={14}/>
              <select value={language} onChange={e => setLanguage(e.target.value as LanguageCode)} className="bg-transparent outline-none" aria-label="Choose language">
                {languageOptions.map(item => <option key={item.code} value={item.code} disabled={!item.available}>{item.name}{!item.available ? ' · coming soon' : ''}</option>)}
              </select>
            </label>
            <button className="relative rounded-full border border-[#e7e1d7] bg-white/70 p-2.5 transition hover:bg-white" onClick={() => notify('You are all caught up.')} aria-label="Notifications">
              <Bell size={17}/><span className="absolute right-2 top-2 h-1.5 w-1.5 rounded-full bg-[#c98270]"/>
            </button>
            <button className="flex h-10 w-10 items-center justify-center rounded-full bg-[#dce4d8] font-display text-lg text-[#53634f]" aria-label="Profile" onClick={() => chooseTab('Profile')}>A</button>
            <button className="rounded-full p-2 lg:hidden" onClick={() => setMenuOpen(!menuOpen)} aria-label={menuOpen ? 'Close menu' : 'Open menu'}>{menuOpen ? <X/> : <Menu/>}</button>
          </div>
        </div>
        {menuOpen && <nav className="border-t border-[#e9e4da] bg-[#f8f5ef] px-5 py-4 lg:hidden">{navItems.map(({label,icon:Icon}) => <button key={label} onClick={() => chooseTab(label)} className="flex w-full items-center gap-3 rounded-xl px-4 py-3 text-left"><Icon size={18}/>{label}</button>)}</nav>}
      </header>

      <main className="mx-auto max-w-[1440px] px-5 pb-12 pt-7 md:px-10 md:pt-10">
        {active === 'Home' && <>
          <section className="hero-panel relative isolate overflow-hidden rounded-[30px] px-6 py-8 text-white md:min-h-[340px] md:px-12 md:py-11">
            <div className="hero-orb"/>
            <div className="relative z-10 max-w-[560px]">
              <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-white/25 bg-white/10 px-3 py-1.5 text-[11px] tracking-[.14em] text-white/85 backdrop-blur-md"><Sparkles size={13}/> {words.badge}</div>
              <p className="mb-1 text-sm font-light text-white/75">{words.greeting}</p>
              <h1 className="font-display text-[42px] leading-[1.08] tracking-[-.04em] sm:text-6xl">{words.headline}</h1>
              <p className="mt-4 max-w-[390px] text-sm leading-6 text-white/75">{words.intro}</p>
            </div>
            <div className="hero-photo absolute bottom-0 right-0 hidden h-full w-[42%] md:block" role="img" aria-label="Mother holding her baby in a peaceful home"/>
            <div className="absolute bottom-6 right-7 hidden items-center gap-2 rounded-full border border-white/20 bg-white/10 px-4 py-2 text-xs text-white/85 backdrop-blur-lg md:flex"><Heart size={14}/> Made for every kind of journey</div>
          </section>

          <section className="mt-8 grid gap-5 xl:grid-cols-[1.45fr_.85fr]">
            <div className="rounded-[26px] border border-[#eae5dc] bg-white/75 p-6 shadow-[0_12px_40px_rgba(73,62,46,.035)] md:p-8">
              <div className="flex flex-wrap items-start justify-between gap-4">
                <div><p className="eyebrow">{words.journey}</p><h2 className="mt-2 font-display text-3xl tracking-[-.03em]">A beautiful chapter is unfolding.</h2><p className="mt-2 text-sm text-[#858579]">This is a sample journey to explore Suhaya.</p></div>
                <span className="rounded-full bg-[#edf1e9] px-3 py-1.5 text-xs font-medium text-[#64765f]">Demo profile</span>
              </div>
              <div className="mt-7 grid gap-6 md:grid-cols-[1fr_1.2fr] md:items-center">
                <div className="rounded-[22px] bg-[#f3eee6] p-5">
                  <div className="flex items-center justify-between"><span className="text-xs font-medium uppercase tracking-[.13em] text-[#8a887b]">Your pregnancy</span><Flower2 className="text-[#b98270]" size={19}/></div>
                  <div className="mt-3 flex items-end gap-2"><span className="font-display text-6xl leading-none">24</span><span className="pb-1 text-sm text-[#77776d]">weeks along</span></div>
                  <p className="mt-2 text-sm text-[#77776d]">Second trimester · Day 3</p>
                  <div className="mt-5 h-2 overflow-hidden rounded-full bg-[#e2ddd2]"><div className="h-full w-[58%] rounded-full bg-[#8fa18a]"/></div>
                  <div className="mt-2 flex justify-between text-[11px] text-[#929084]"><span>Journey begins</span><span>40 weeks</span></div>
                </div>
                <div className="px-1">
                  <p className="text-sm text-[#858579]">A moment to look forward to</p>
                  <h3 className="mt-2 font-display text-3xl">Your next little milestone</h3>
                  <p className="mt-2 max-w-sm text-sm leading-6 text-[#77776d]">Your care team can help you understand which check-ups and tests are right for your pregnancy.</p>
                  <button onClick={() => chooseTab('My journey')} className="mt-5 inline-flex items-center gap-2 text-sm font-semibold text-[#687a63] hover:gap-3">Explore your journey <ArrowRight size={16}/></button>
                </div>
              </div>
              <div className="mt-7 grid grid-cols-3 gap-3 border-t border-[#eee9e0] pt-5">
                <MiniMetric icon={<CalendarDays size={17}/>} label="Next check-in" value="Friday"/>
                <MiniMetric icon={<Heart size={17}/>} label="Your focus" value="Rest & care"/>
                <MiniMetric icon={<Baby size={17}/>} label="Little one" value="Growing"/>
              </div>
            </div>

            <div className="rounded-[26px] border border-[#eae5dc] bg-[#e9eee6] p-6 md:p-7">
              <div className="flex items-center justify-between"><p className="eyebrow text-[#71806b]">{words.daily}</p><Sun size={19} className="text-[#8a9b80]"/></div>
              <h2 className="mt-2 font-display text-3xl">Small things,<br/><em>softly done.</em></h2>
              <p className="mt-2 text-sm text-[#788173]">A few reminders for today.</p>
              <div className="mt-5 space-y-2">
                {['Drink a glass of water','Take a little fresh-air break','Make time to rest'].map((task,i) => <button key={task} onClick={() => toggleTask(task)} className="flex w-full items-center gap-3 rounded-2xl bg-white/70 px-3 py-3 text-left text-sm transition hover:bg-white">
                  <span className={`flex h-5 w-5 items-center justify-center rounded-full border ${completed.includes(task) ? 'border-[#879a80] bg-[#879a80] text-white' : 'border-[#b7c2b1] text-transparent'}`}><Check size={12}/></span>
                  <span className={completed.includes(task) ? 'text-[#9a9b90] line-through' : 'text-[#53594e]'}>{task}</span>
                </button>)}
              </div>
              <p className="mt-4 text-[11px] leading-5 text-[#7b8675]">Gentle ideas only. Follow your clinician's advice for your individual needs.</p>
            </div>
          </section>

          <section className="mt-10">
            <div className="mb-5 flex items-end justify-between"><div><p className="eyebrow">THOUGHTFUL NOTES FOR YOU</p><h2 className="mt-1 font-display text-3xl">{words.explore}</h2></div><button onClick={() => chooseTab('Learn')} className="hidden items-center gap-1 text-sm font-medium text-[#71816b] sm:flex">Visit the library <ArrowRight size={15}/></button></div>
            <div className="grid gap-4 md:grid-cols-3">{lessons.map(item => <article key={item.title} className="group overflow-hidden rounded-[22px] border border-[#eae5dc] bg-white/75">
              <div className="h-40 overflow-hidden"><img src={item.image} alt="" className="h-full w-full object-cover transition duration-700 group-hover:scale-105"/></div>
              <div className="p-5"><p className="eyebrow">{item.tag}</p><h3 className="mt-2 font-display text-[22px] leading-snug">{item.title}</h3><div className="mt-4 flex items-center justify-between text-xs text-[#929084]"><span>{item.time}</span><button onClick={() => chooseTab('Learn')} className="flex items-center gap-1 font-semibold text-[#73816c]">Read <ArrowRight size={14}/></button></div></div>
            </article>)}</div>
          </section>
        </>}

        {active === 'My journey' && <PageTitle eyebrow="YOUR JOURNEY, YOUR PACE" title="Every week, a new chapter." intro="Keep your pregnancy dates and milestones together. Date estimates are informational and should be checked with your clinician." icon={<Flower2/>}>
          <div className="grid gap-5 lg:grid-cols-[1fr_1fr]"><Panel><p className="eyebrow">CURRENT STAGE · SAMPLE DATA</p><div className="mt-3 flex items-end gap-2"><span className="font-display text-7xl">24</span><span className="pb-2 text-[#858579]">weeks + 3 days</span></div><p className="mt-2 text-sm text-[#77776d]">Second trimester</p><div className="mt-6 h-2 rounded-full bg-[#eee9e0]"><div className="h-full w-[61%] rounded-full bg-[#8fa18a]"/></div><p className="mt-3 text-xs text-[#8a887b]">Progress illustration only · not a medical measurement</p></Panel><Panel><p className="eyebrow">DATES & CHECK-INS</p><InfoRow icon={<CalendarDays/>} title="Estimated due date" detail="Shown only as sample data · confirm with your care team"/><InfoRow icon={<Stethoscope/>} title="Antenatal appointments" detail="Add the dates your clinician recommends"/><button onClick={() => notify('Pregnancy date editing will be enabled after secure sign-in is connected.')} className="mt-4 rounded-full bg-[#e9eee6] px-4 py-2.5 text-sm font-semibold text-[#64765f]">Set up my dates</button></Panel></div>
          <Panel><h3 className="font-display text-2xl">Your journey timeline</h3><div className="mt-5 space-y-5"><TimelineItem title="First trimester" detail="Early pregnancy and first antenatal conversations" done/><TimelineItem title="Second trimester" detail="You are exploring this chapter in the sample profile" active/><TimelineItem title="Third trimester" detail="Preparing for birth and the weeks ahead"/><TimelineItem title="Postpartum" detail="Recovery, feeding support and newborn care"/></div></Panel>
        </PageTitle>}

        {active === 'Learn' && <PageTitle eyebrow="A LIBRARY THAT GROWS WITH YOU" title="Knowledge, with kindness." intro="Clear, reviewed information to help you prepare questions and have more confident conversations with your care team." icon={<BookOpen/>}>
          <div className="grid gap-4 md:grid-cols-3">{lessons.map(x => <article className="overflow-hidden rounded-[22px] border border-[#eae5dc] bg-white/75" key={x.title}><img src={x.image} alt="" className="h-44 w-full object-cover"/><div className="p-5"><p className="eyebrow">{x.tag}</p><h3 className="mt-2 font-display text-2xl">{x.title}</h3><p className="mt-3 text-sm text-[#858579]">{x.time} · Educational overview</p><button onClick={() => notify('Reviewed article content will be published after clinical review.')} className="mt-5 flex items-center gap-2 text-sm font-semibold text-[#71816b]">Explore topic <ArrowRight size={15}/></button></div></article>)}</div>
          <div className="rounded-[22px] border border-[#e9e4da] bg-[#f0e8df] p-6"><div className="flex items-start gap-3"><ShieldCheck className="mt-1 shrink-0 text-[#9c7565]"/><div><h3 className="font-display text-2xl">Carefully considered, never a diagnosis.</h3><p className="mt-2 max-w-3xl text-sm leading-6 text-[#77776d]">Health content must be reviewed by qualified clinicians and adapted for local guidance. Suhaya does not diagnose, interpret scans, or replace advice from your maternity care team. If you have urgent or worrying symptoms, seek prompt medical care.</p></div></div></div>
        </PageTitle>}

        {active === 'My records' && <PageTitle eyebrow="YOUR PRIVATE SPACE" title="Your records, together." intro="A place to organise your reports and documents when secure private storage is connected." icon={<FileText/>}>
          <div className="rounded-[26px] border border-dashed border-[#cfcabd] bg-white/60 p-8 text-center md:p-14"><span className="mx-auto flex h-14 w-14 items-center justify-center rounded-2xl bg-[#e9eee6] text-[#75856f]"><Upload size={24}/></span><h3 className="mt-5 font-display text-3xl">Keep important things close.</h3><p className="mx-auto mt-2 max-w-md text-sm leading-6 text-[#858579]">Your ultrasound reports, lab results and prescriptions can live in one organised place. Secure uploads are not enabled in this preview.</p><button onClick={() => notify('Record uploads will be enabled after private storage and patient authentication are configured.')} className="mt-6 rounded-full bg-[#687a63] px-5 py-3 text-sm font-semibold text-white">Upload a record <Plus size={15} className="ml-1 inline"/></button></div>
          <div className="grid gap-4 sm:grid-cols-3"><RecordType icon={<FileText/>} label="Lab reports" detail="Blood work and test results"/><RecordType icon={<Baby/>} label="Ultrasound" detail="Scans and visit notes"/><RecordType icon={<Stethoscope/>} label="Prescriptions" detail="Documents from your clinician"/></div>
        </PageTitle>}

        {active === 'Profile' && <PageTitle eyebrow="YOUR SPACE, YOUR CHOICES" title="A little more about you." intro="Your preferences help shape a more comfortable and accessible experience." icon={<UserRound/>}>
          <Panel><div className="flex items-center gap-4"><div className="flex h-16 w-16 items-center justify-center rounded-full bg-[#dce4d8] font-display text-3xl text-[#53634f]">A</div><div><h3 className="font-display text-2xl">Aarohi</h3><p className="text-sm text-[#858579]">Sample profile · Not a real patient</p></div></div><div className="mt-7 grid gap-5 sm:grid-cols-2"><div><p className="eyebrow">PREFERRED LANGUAGE</p><select value={language} onChange={e => setLanguage(e.target.value as LanguageCode)} className="mt-2 w-full rounded-xl border border-[#e5dfd5] bg-[#faf8f3] px-4 py-3 text-sm">{languageOptions.map(item => <option key={item.code} value={item.code} disabled={!item.available}>{item.name}{!item.available ? ' · coming soon' : ''}</option>)}</select></div><div><p className="eyebrow">NOTIFICATIONS</p><button onClick={() => notify('Notification preferences will be available with account settings.')} className="mt-2 flex w-full items-center justify-between rounded-xl border border-[#e5dfd5] bg-[#faf8f3] px-4 py-3 text-sm">Manage reminders <ChevronRight size={16}/></button></div></div></Panel>
          <Panel><h3 className="font-display text-2xl">Your privacy matters.</h3><p className="mt-2 text-sm leading-6 text-[#858579]">Before real patient information is stored, Suhaya will provide clear consent, secure account access, data export and deletion controls, and transparent privacy information.</p><div className="mt-4 flex items-center gap-2 text-sm text-[#71816b]"><ShieldCheck size={17}/> Privacy-first product design</div></Panel>
        </PageTitle>}

        <footer className="mt-12 flex flex-col gap-3 border-t border-[#e9e4da] pt-6 text-xs text-[#929084] sm:flex-row sm:items-center sm:justify-between"><span className="font-display text-lg text-[#5d6556]">suhaya<span className="text-[#c98270]">.</span></span><span>Growing together, every step.</span><span>Preview experience · Synthetic information only</span></footer>
      </main>

      <button onClick={() => setReminderOpen(true)} className="fixed bottom-5 right-5 z-30 flex items-center gap-2 rounded-full bg-[#687a63] px-5 py-3 text-sm font-semibold text-white shadow-[0_12px_30px_rgba(60,78,56,.22)] transition hover:-translate-y-1 hover:bg-[#586b53]"><Plus size={17}/> {words.addReminder}</button>
      {reminderOpen && <div className="fixed inset-0 z-50 grid place-items-center bg-[#27291f]/40 p-4 backdrop-blur-sm" role="presentation" onMouseDown={e => {if(e.target === e.currentTarget) setReminderOpen(false)}}><div role="dialog" aria-modal="true" aria-labelledby="reminder-title" className="w-full max-w-md rounded-[26px] bg-[#faf8f3] p-6 shadow-2xl"><div className="flex items-center justify-between"><div><p className="eyebrow">A NOTE TO YOUR FUTURE SELF</p><h2 id="reminder-title" className="mt-1 font-display text-3xl">Add a reminder</h2></div><button onClick={() => setReminderOpen(false)} aria-label="Close dialog" className="rounded-full p-2 hover:bg-[#eee9e0]"><X size={18}/></button></div><label className="mt-6 block text-sm font-medium">What would you like to remember?</label><input value={reminderText} onChange={e => setReminderText(e.target.value)} placeholder="e.g. Ask about my next check-up" className="mt-2 w-full rounded-xl border border-[#e5dfd5] bg-white px-4 py-3 text-sm outline-none focus:border-[#8fa18a]" onKeyDown={e => {if(e.key === 'Enter' && reminderText.trim()){setReminders([...reminders, reminderText.trim()]);setReminderText('');setReminderOpen(false)}}}/><button disabled={!reminderText.trim()} onClick={() => {setReminders([...reminders, reminderText.trim()]);setReminderText('');setReminderOpen(false)}} className="mt-4 w-full rounded-full bg-[#687a63] py-3 text-sm font-semibold text-white disabled:opacity-40">{words.saveReminder}</button><p className="mt-3 text-xs text-[#929084]">Preview only: reminders are kept in this browser session and are not synced or sent.</p></div></div>}
      {toast && <div role="status" className="fixed bottom-20 left-1/2 z-[60] -translate-x-1/2 rounded-full bg-[#393b31] px-5 py-3 text-sm text-white shadow-xl">{toast}</div>}
    </div>
  )
}


function LandingPage({onEnter}:{onEnter:()=>void}) {
  const [spot, setSpot] = useState({x: 0, y: 0})
  const [menuOpen, setMenuOpen] = useState(false)
  const links = ['Our approach', 'Your journey', 'Gentle guidance']
  return <main className="landing" onPointerMove={event => setSpot({x:event.clientX,y:event.clientY})}>
    <div className="landing-photo" />
    <div className="landing-wash" />
    <div className="landing-spotlight" style={{background:`radial-gradient(420px circle at ${spot.x}px ${spot.y}px, rgba(255,255,255,.17), transparent 72%)`}} />
    <header className="landing-nav">
      <div className="landing-brand"><span className="landing-mark"><Flower2 size={22}/></span><span>suhaya<span className="text-[#f0c2ad]">.</span></span></div>
      <nav className="landing-glass landing-links">{links.map(link=><button key={link} onClick={onEnter}>{link}</button>)}</nav>
      <button className="landing-glass landing-enter" onClick={onEnter}><span className="landing-dot"/> Explore Suhaya <ArrowRight size={15}/></button>
      <button className="landing-glass landing-menu" onClick={()=>setMenuOpen(!menuOpen)} aria-label={menuOpen?'Close menu':'Open menu'}>{menuOpen?<X/>:<Menu/>}</button>
    </header>
    {menuOpen && <div className="landing-mobile-menu"><button onClick={()=>{setMenuOpen(false);onEnter()}}>Our approach</button><button onClick={()=>{setMenuOpen(false);onEnter()}}>Your journey</button><button onClick={()=>{setMenuOpen(false);onEnter()}}>Gentle guidance</button><button onClick={()=>{setMenuOpen(false);onEnter()}}>Explore Suhaya <ArrowRight size={16}/></button></div>}
    <section className="landing-copy">
      <div className="landing-badge landing-glass"><span className="landing-sparkle">✳</span> A GENTLER WAY THROUGH MOTHERHOOD</div>
      <p className="landing-kicker">For the moments that make a mother.</p>
      <h1>Growing together,<br/><em>every step.</em></h1>
      <p className="landing-description">A thoughtful companion for pregnancy, postpartum and the beautiful beginning of life with your little one.</p>
      <button className="landing-cta" onClick={onEnter}>Begin your journey <span><ArrowRight size={18}/></span></button>
    </section>
    <div className="landing-bottom">
      <div className="landing-note landing-glass"><div className="landing-note-image"/><div><span>CARE THAT GROWS WITH YOU</span><strong>From first flutter to first hello.</strong></div><ArrowRight size={17}/></div>
      <div className="landing-values"><div><strong>Patient-first</strong><span>Your journey, your pace</span></div><i/><div><strong>Rooted in care</strong><span>Thoughtful, reviewed guidance</span></div></div>
      <p className="landing-footnote">Growing together, every step. <span>·</span> A wellness companion, not a medical replacement.</p>
    </div>
  </main>
}

function MiniMetric({icon,label,value}:{icon:React.ReactNode;label:string;value:string}) { return <div className="flex items-start gap-2 text-[#87947e]"><span className="mt-0.5">{icon}</span><div><p className="text-[11px] text-[#969387]">{label}</p><p className="mt-0.5 text-xs font-semibold text-[#5d6556]">{value}</p></div></div> }
function Panel({children}:{children:React.ReactNode}) { return <section className="rounded-[24px] border border-[#eae5dc] bg-white/75 p-6 shadow-[0_12px_40px_rgba(73,62,46,.035)] md:p-7">{children}</section> }
function PageTitle({eyebrow,title,intro,icon,children}:{eyebrow:string;title:string;intro:string;icon:React.ReactNode;children:React.ReactNode}) { return <div className="space-y-6"><div className="flex items-start gap-4"><span className="mt-1 flex h-12 w-12 shrink-0 items-center justify-center rounded-2xl bg-[#e9eee6] text-[#71816b]">{icon}</span><div><p className="eyebrow">{eyebrow}</p><h1 className="mt-1 font-display text-4xl tracking-[-.04em] md:text-5xl">{title}</h1><p className="mt-2 max-w-2xl text-sm leading-6 text-[#858579]">{intro}</p></div></div>{children}</div> }
function InfoRow({icon,title,detail}:{icon:React.ReactNode;title:string;detail:string}) { return <div className="mt-5 flex gap-3"><span className="text-[#899a82]">{icon}</span><div><p className="text-sm font-semibold">{title}</p><p className="mt-1 text-xs leading-5 text-[#929084]">{detail}</p></div></div> }
function TimelineItem({title,detail,done,active}:{title:string;detail:string;done?:boolean;active?:boolean}) { return <div className="flex gap-4"><span className={`mt-1 flex h-7 w-7 shrink-0 items-center justify-center rounded-full ${done ? 'bg-[#879a80] text-white' : active ? 'border-2 border-[#879a80] bg-[#edf1e9] text-[#71816b]' : 'border border-[#ded9cf] text-transparent'}`}>{done ? <Check size={14}/> : <span className="h-2 w-2 rounded-full bg-current"/>}</span><div><p className="text-sm font-semibold">{title}{active && <span className="ml-2 rounded-full bg-[#edf1e9] px-2 py-1 text-[10px] font-medium text-[#71816b]">CURRENT</span>}</p><p className="mt-1 text-sm text-[#929084]">{detail}</p></div></div> }
function RecordType({icon,label,detail}:{icon:React.ReactNode;label:string;detail:string}) { return <div className="flex items-center gap-3 rounded-2xl border border-[#eae5dc] bg-white/70 p-4"><span className="text-[#8b9a83]">{icon}</span><div><p className="text-sm font-semibold">{label}</p><p className="mt-1 text-xs text-[#929084]">{detail}</p></div></div> }

export default App