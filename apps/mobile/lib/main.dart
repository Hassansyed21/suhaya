import 'package:flutter/material.dart';

const ink = Color(0xFF393B31);
const sage = Color(0xFF84937D);
const clay = Color(0xFFC98270);
const cream = Color(0xFFF8F5EF);
const mist = Color(0xFFE9EEE6);

void main() => runApp(const SuhayaApp());

class SuhayaApp extends StatelessWidget {
  const SuhayaApp({super.key});

  @override
  Widget build(BuildContext context) {
    final base = ThemeData(
      useMaterial3: true,
      scaffoldBackgroundColor: cream,
      colorScheme: ColorScheme.fromSeed(seedColor: sage, surface: cream),
      textTheme: const TextTheme().apply(bodyColor: ink, displayColor: ink),
      appBarTheme: const AppBarTheme(backgroundColor: cream, foregroundColor: ink, elevation: 0),
    );
    return MaterialApp(
      title: 'Suhaya',
      debugShowCheckedModeBanner: false,
      theme: base.copyWith(
        textTheme: base.textTheme.copyWith(
          headlineLarge: const TextStyle(fontFamily: 'serif', fontSize: 34, color: ink, height: 1.1),
          headlineMedium: const TextStyle(fontFamily: 'serif', fontSize: 27, color: ink, height: 1.12),
          titleLarge: const TextStyle(fontFamily: 'serif', fontSize: 23, color: ink),
        ),
      ),
      home: const PatientShell(),
    );
  }
}

class PatientShell extends StatefulWidget {
  const PatientShell({super.key});

  @override
  State<PatientShell> createState() => _PatientShellState();
}

class _PatientShellState extends State<PatientShell> {
  int selected = 0;
  final reminders = <String>['Antenatal appointment · Friday, 10:30 AM'];

  final pages = const [
    HomePage(),
    JourneyPage(),
    LearnPage(),
    RecordsPage(),
    ProfilePage(),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        titleSpacing: 20,
        title: Row(children: [
          Container(
            height: 36, width: 36,
            decoration: const BoxDecoration(color: mist, shape: BoxShape.circle),
            child: const Icon(Icons.local_florist_outlined, color: sage, size: 20),
          ),
          const SizedBox(width: 10),
          Text('suhaya', style: const TextStyle(fontFamily: 'serif', fontSize: 28, color: ink, letterSpacing: -1.2)),
          const Text('.', style: TextStyle(color: clay, fontSize: 26)),
        ]),
        actions: [
          IconButton(
            tooltip: 'Notifications',
            onPressed: () => _toast('You are all caught up.'),
            icon: const Icon(Icons.notifications_none_rounded),
          ),
          const Padding(
            padding: EdgeInsets.only(right: 16),
            child: CircleAvatar(backgroundColor: Color(0xFFDCE4D8), child: Text('A', style: TextStyle(color: Color(0xFF53634F)))),
          ),
        ],
      ),
      body: IndexedStack(index: selected, children: pages),
      bottomNavigationBar: NavigationBar(
        selectedIndex: selected,
        onDestinationSelected: (value) => setState(() => selected = value),
        backgroundColor: cream,
        indicatorColor: mist,
        destinations: const [
          NavigationDestination(icon: Icon(Icons.home_outlined), selectedIcon: Icon(Icons.home_rounded), label: 'Home'),
          NavigationDestination(icon: Icon(Icons.spa_outlined), selectedIcon: Icon(Icons.spa_rounded), label: 'Journey'),
          NavigationDestination(icon: Icon(Icons.menu_book_outlined), selectedIcon: Icon(Icons.menu_book_rounded), label: 'Learn'),
          NavigationDestination(icon: Icon(Icons.folder_open_outlined), selectedIcon: Icon(Icons.folder_rounded), label: 'Records'),
          NavigationDestination(icon: Icon(Icons.person_outline), selectedIcon: Icon(Icons.person), label: 'Profile'),
        ],
      ),
      floatingActionButton: selected == 0 ? FloatingActionButton.extended(
        backgroundColor: const Color(0xFF687A63),
        foregroundColor: Colors.white,
        onPressed: _addReminder,
        icon: const Icon(Icons.add),
        label: const Text('Reminder'),
      ) : null,
    );
  }

  void _toast(String message) {
    ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(message), behavior: SnackBarBehavior.floating));
  }

  Future<void> _addReminder() async {
    final controller = TextEditingController();
    final value = await showDialog<String>(
      context: context,
      builder: (context) => AlertDialog(
        backgroundColor: cream,
        title: Text('A note to remember', style: const TextStyle(fontFamily: 'serif', fontSize: 24, color: ink)),
        content: TextField(controller: controller, autofocus: true, decoration: const InputDecoration(hintText: 'e.g. Ask about my next check-up')),
        actions: [
          TextButton(onPressed: () => Navigator.pop(context), child: const Text('Cancel')),
          FilledButton(onPressed: () => Navigator.pop(context, controller.text.trim()), child: const Text('Save')),
        ],
      ),
    );
    controller.dispose();
    if (value != null && value.isNotEmpty && mounted) {
      setState(() => reminders.add(value));
      _toast('Saved in this preview session only.');
    }
  }
}

class PageFrame extends StatelessWidget {
  const PageFrame({super.key, required this.child});
  final Widget child;
  @override
  Widget build(BuildContext context) => SingleChildScrollView(
    padding: const EdgeInsets.fromLTRB(18, 12, 18, 100),
    child: Center(child: ConstrainedBox(constraints: const BoxConstraints(maxWidth: 720), child: child)),
  );
}

class Eyebrow extends StatelessWidget {
  const Eyebrow(this.text, {super.key});
  final String text;
  @override
  Widget build(BuildContext context) => Text(text.toUpperCase(), style: const TextStyle(fontSize: 10, fontWeight: FontWeight.w700, letterSpacing: 1.5, color: Color(0xFF929084)));
}

class SoftCard extends StatelessWidget {
  const SoftCard({super.key, required this.child, this.color = Colors.white});
  final Widget child;
  final Color color;
  @override
  Widget build(BuildContext context) => Container(
    width: double.infinity,
    padding: const EdgeInsets.all(20),
    decoration: BoxDecoration(color: color.withValues(alpha: .78), borderRadius: BorderRadius.circular(24), border: Border.all(color: const Color(0xFFEAE5DC))),
    child: child,
  );
}

class HomePage extends StatefulWidget {
  const HomePage({super.key});
  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  final done = <String>{'Drink a glass of water'};
  final tasks = const ['Drink a glass of water', 'Take a little fresh-air break', 'Make time to rest'];
  @override
  Widget build(BuildContext context) => PageFrame(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
    Container(
      width: double.infinity,
      padding: const EdgeInsets.all(24),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(28),
        gradient: const LinearGradient(colors: [Color(0xFF53664F), Color(0xFF9A9B7C)], begin: Alignment.topLeft, end: Alignment.bottomRight),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Container(padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 7), decoration: BoxDecoration(color: Colors.white.withValues(alpha: .12), borderRadius: BorderRadius.circular(30), border: Border.all(color: Colors.white24)), child: const Text('✧  YOUR GENTLE SPACE TO GROW', style: TextStyle(color: Colors.white, fontSize: 10, letterSpacing: 1))),
        const SizedBox(height: 22),
        const Text('A little hello, a little care.', style: TextStyle(color: Colors.white70, fontSize: 13)),
        const SizedBox(height: 8),
        Text('Growing together,\nevery step.', style: const TextStyle(fontFamily: 'serif', fontSize: 40, height: 1.05, color: Colors.white)),
        const SizedBox(height: 12),
        const Text('A calmer place for your pregnancy journey, your questions and all the little moments in between.', style: TextStyle(color: Colors.white70, height: 1.6, fontSize: 13)),
      ]),
    ),
    const SizedBox(height: 22),
    const Eyebrow('Your journey'),
    const SizedBox(height: 8),
    Text('A beautiful chapter is unfolding.', style: Theme.of(context).textTheme.headlineMedium),
    const SizedBox(height: 6),
    const Text('This is a sample journey to explore Suhaya.', style: TextStyle(color: Color(0xFF858579), fontSize: 12)),
    const SizedBox(height: 14),
    SoftCard(color: const Color(0xFFF3EEE6), child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      const Eyebrow('Sample pregnancy profile'),
      const SizedBox(height: 8),
      Row(crossAxisAlignment: CrossAxisAlignment.end, children: [
        Text('24', style: const TextStyle(fontFamily: 'serif', fontSize: 58, height: 1, color: ink)),
        const Padding(padding: EdgeInsets.only(left: 8, bottom: 8), child: Text('weeks along', style: TextStyle(color: Color(0xFF77776D)))),
      ]),
      const SizedBox(height: 5),
      const Text('Second trimester · Day 3', style: TextStyle(color: Color(0xFF77776D), fontSize: 12)),
      const SizedBox(height: 18),
      ClipRRect(borderRadius: BorderRadius.circular(20), child: const LinearProgressIndicator(value: .58, minHeight: 7, backgroundColor: Color(0xFFE2DDD2), color: sage)),
      const SizedBox(height: 7),
      const Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [Text('Journey begins', style: TextStyle(fontSize: 10, color: Color(0xFF929084))), Text('40 weeks', style: TextStyle(fontSize: 10, color: Color(0xFF929084)))]),
    ])),
    const SizedBox(height: 22),
    SoftCard(color: mist, child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      const Eyebrow('A gentle daily rhythm'),
      const SizedBox(height: 8),
      Text('Small things, softly done.', style: Theme.of(context).textTheme.headlineMedium),
      const SizedBox(height: 14),
      ...tasks.map((task) => Material(color: Colors.transparent, child: CheckboxListTile(
        contentPadding: EdgeInsets.zero,
        dense: true,
        controlAffinity: ListTileControlAffinity.leading,
        activeColor: sage,
        value: done.contains(task),
        title: Text(task, style: TextStyle(fontSize: 13, color: done.contains(task) ? Colors.black45 : ink, decoration: done.contains(task) ? TextDecoration.lineThrough : null)),
        onChanged: (value) => setState(() => value == true ? done.add(task) : done.remove(task)),
      ))),
      const Text('Gentle ideas only. Follow your clinician’s advice for your individual needs.', style: TextStyle(fontSize: 10, color: Color(0xFF7B8675), height: 1.5)),
    ])),
    const SizedBox(height: 22),
    const Eyebrow('Thoughtful notes for you'),
    const SizedBox(height: 8),
    Text('A little to explore', style: Theme.of(context).textTheme.headlineMedium),
    const SizedBox(height: 12),
    const ArticleTile(title: 'A little more about week 24', category: 'YOUR SECOND TRIMESTER', time: '4 min read'),
    const ArticleTile(title: 'Everyday nourishment, the Indian way', category: 'NOURISH', time: '6 min read'),
    const ArticleTile(title: 'Making space for a slower day', category: 'WELLBEING', time: '3 min read'),
    const SizedBox(height: 12),
    const PreviewNotice(),
  ]));
}

class ArticleTile extends StatelessWidget {
  const ArticleTile({super.key, required this.title, required this.category, required this.time});
  final String title, category, time;
  @override
  Widget build(BuildContext context) => Container(
    margin: const EdgeInsets.only(bottom: 10),
    padding: const EdgeInsets.all(16),
    decoration: BoxDecoration(color: Colors.white.withValues(alpha: .8), borderRadius: BorderRadius.circular(18), border: Border.all(color: const Color(0xFFEAE5DC))),
    child: Row(children: [
      Container(height: 42, width: 42, decoration: BoxDecoration(color: mist, borderRadius: BorderRadius.circular(14)), child: const Icon(Icons.auto_stories_outlined, color: sage)),
      const SizedBox(width: 12),
      Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(category, style: const TextStyle(fontSize: 9, letterSpacing: 1, color: Color(0xFF929084), fontWeight: FontWeight.w700)),
        const SizedBox(height: 4),
        Text(title, style: const TextStyle(fontFamily: 'serif', fontSize: 18, color: ink)),
        const SizedBox(height: 3),
        Text('$time · Preview content', style: const TextStyle(fontSize: 10, color: Color(0xFF929084))),
      ])),
      const Icon(Icons.chevron_right, color: sage),
    ]),
  );
}

class JourneyPage extends StatelessWidget {
  const JourneyPage({super.key});
  @override
  Widget build(BuildContext context) => PageFrame(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
    const Eyebrow('Your journey, your pace'),
    Text('Every week, a new chapter.', style: Theme.of(context).textTheme.headlineLarge),
    const SizedBox(height: 8),
    const Text('Keep pregnancy dates and milestones together. Date estimates are informational and should be checked with your clinician.', style: TextStyle(color: Color(0xFF858579), height: 1.6)),
    const SizedBox(height: 20),
    const SoftCard(color: Color(0xFFF3EEE6), child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Eyebrow('Current stage · sample data'),
      SizedBox(height: 8),
      Text('24 weeks + 3 days', style: TextStyle(fontSize: 30, color: ink, fontWeight: FontWeight.w300)),
      SizedBox(height: 8),
      Text('Second trimester · Sample only', style: TextStyle(color: Color(0xFF77776D))),
    ])),
    const SizedBox(height: 18),
    const SoftCard(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Eyebrow('Journey timeline'),
      SizedBox(height: 18),
      TimelineRow(title: 'First trimester', detail: 'Early pregnancy and first antenatal conversations', done: true),
      TimelineRow(title: 'Second trimester', detail: 'You are exploring this chapter in the sample profile', current: true),
      TimelineRow(title: 'Third trimester', detail: 'Preparing for birth and the weeks ahead'),
      TimelineRow(title: 'Postpartum', detail: 'Recovery, feeding support and newborn care'),
    ])),
    const PreviewNotice(),
  ]));
}

class TimelineRow extends StatelessWidget {
  const TimelineRow({super.key, required this.title, required this.detail, this.done = false, this.current = false});
  final String title, detail;
  final bool done, current;
  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(bottom: 18),
    child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Icon(done ? Icons.check_circle : current ? Icons.radio_button_checked : Icons.circle_outlined, size: 20, color: sage),
      const SizedBox(width: 12),
      Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(title, style: const TextStyle(fontWeight: FontWeight.w600, color: ink)),
        const SizedBox(height: 4),
        Text(detail, style: const TextStyle(fontSize: 12, height: 1.5, color: Color(0xFF929084))),
      ])),
    ]),
  );
}

class LearnPage extends StatelessWidget {
  const LearnPage({super.key});
  @override
  Widget build(BuildContext context) => PageFrame(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
    const Eyebrow('A library that grows with you'),
    Text('Knowledge, with kindness.', style: Theme.of(context).textTheme.headlineLarge),
    const SizedBox(height: 8),
    const Text('Clear, reviewed information to help you prepare questions and have more confident conversations with your care team.', style: TextStyle(color: Color(0xFF858579), height: 1.6)),
    const SizedBox(height: 18),
    const ArticleTile(title: 'A little more about week 24', category: 'PREGNANCY', time: '4 min read'),
    const ArticleTile(title: 'Everyday nourishment, the Indian way', category: 'NOURISH', time: '6 min read'),
    const ArticleTile(title: 'Making space for a slower day', category: 'WELLBEING', time: '3 min read'),
    const PreviewNotice(),
  ]));
}

class RecordsPage extends StatelessWidget {
  const RecordsPage({super.key});
  @override
  Widget build(BuildContext context) => PageFrame(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
    const Eyebrow('Your private space'),
    Text('Your records, together.', style: Theme.of(context).textTheme.headlineLarge),
    const SizedBox(height: 8),
    const Text('Organise reports and documents in one place when secure private storage is configured.', style: TextStyle(color: Color(0xFF858579), height: 1.6)),
    const SizedBox(height: 22),
    const SoftCard(child: Column(children: [
      Icon(Icons.folder_open_outlined, size: 42, color: sage),
      SizedBox(height: 14),
      Text('Keep important things close.', style: TextStyle(fontSize: 20, color: ink)),
      SizedBox(height: 8),
      Text('Secure record upload is not enabled in this preview.', textAlign: TextAlign.center, style: TextStyle(color: Color(0xFF858579), fontSize: 12)),
    ])),
    const SizedBox(height: 16),
    const RecordRow(icon: Icons.description_outlined, title: 'Lab reports', subtitle: 'Blood work and test results'),
    const RecordRow(icon: Icons.child_friendly_outlined, title: 'Ultrasound', subtitle: 'Scans and visit notes'),
    const RecordRow(icon: Icons.medical_services_outlined, title: 'Prescriptions', subtitle: 'Documents from your clinician'),
    const PreviewNotice(),
  ]));
}

class RecordRow extends StatelessWidget {
  const RecordRow({super.key, required this.icon, required this.title, required this.subtitle});
  final IconData icon;
  final String title, subtitle;
  @override
  Widget build(BuildContext context) => Container(
    margin: const EdgeInsets.only(bottom: 9),
    padding: const EdgeInsets.all(15),
    decoration: BoxDecoration(color: Colors.white.withValues(alpha: .75), borderRadius: BorderRadius.circular(16), border: Border.all(color: const Color(0xFFEAE5DC))),
    child: Row(children: [
      Icon(icon, color: sage), const SizedBox(width: 12),
      Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(title, style: const TextStyle(fontWeight: FontWeight.w600, color: ink)),
        Text(subtitle, style: const TextStyle(fontSize: 11, color: Color(0xFF929084))),
      ]),
    ]),
  );
}

class ProfilePage extends StatelessWidget {
  const ProfilePage({super.key});
  @override
  Widget build(BuildContext context) => PageFrame(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
    const Eyebrow('Your space, your choices'),
    Text('A little more about you.', style: Theme.of(context).textTheme.headlineLarge),
    const SizedBox(height: 18),
    const SoftCard(child: Row(children: [
      CircleAvatar(radius: 28, backgroundColor: Color(0xFFDCE4D8), child: Text('A', style: TextStyle(fontSize: 22, color: Color(0xFF53634F)))),
      SizedBox(width: 14),
      Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text('Aarohi', style: TextStyle(fontSize: 19, color: ink)),
        Text('Sample profile · Not a real patient', style: TextStyle(fontSize: 11, color: Color(0xFF929084))),
      ]),
    ])),
    const SizedBox(height: 16),
    const SoftCard(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Eyebrow('Language preference'),
      SizedBox(height: 10),
      Text('English · Hindi · Kannada · Tamil preview', style: TextStyle(color: ink)),
      SizedBox(height: 18),
      Eyebrow('Privacy'),
      SizedBox(height: 8),
      Text('Secure sign-in, consent, data export and deletion controls will be enabled before patient onboarding.', style: TextStyle(fontSize: 12, height: 1.5, color: Color(0xFF858579))),
    ])),
    const PreviewNotice(),
  ]));
}

class PreviewNotice extends StatelessWidget {
  const PreviewNotice({super.key});
  @override
  Widget build(BuildContext context) => Container(
    margin: const EdgeInsets.only(top: 20),
    padding: const EdgeInsets.all(14),
    decoration: BoxDecoration(color: const Color(0xFFF0E8DF), borderRadius: BorderRadius.circular(16)),
    child: const Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Icon(Icons.info_outline, color: Color(0xFF9C7565), size: 18),
      SizedBox(width: 10),
      Expanded(child: Text('Preview only. Use synthetic information. Suhaya is not a diagnosis or a replacement for your maternity care team.', style: TextStyle(fontSize: 11, height: 1.5, color: Color(0xFF77776D)))),
    ]),
  );
}
