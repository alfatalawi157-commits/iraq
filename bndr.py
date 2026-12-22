import 'package:flutter/material.dart';

void main() {
  runApp(const BandarStoreApp());
}

class BandarStoreApp extends StatelessWidget {
  const BandarStoreApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'بندر ستور',
      theme: ThemeData(
        primarySwatch: Colors.indigo,
        scaffoldBackgroundColor: Colors.white,
      ),
      home: const HomePage(),
    );
  }
}

class HomePage extends StatelessWidget {
  const HomePage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('بندر ستور'),
        backgroundColor: Colors.indigo[900],
      ),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Icon(Icons.star, size: 80, color: Colors.amber),
            const SizedBox(height: 20),
            const Text(
              'أهلاً بكم في بندر ستور',
              style: TextStyle(
                  fontSize: 24, fontWeight: bold),
            ),
            const SizedBox(height: 20),
            ElevatedButton(
              onPressed: () {
                // الانتقال لباقات VIP
              },
              child: const Text('استكشاف الباقات'),
            ),
          ],
        ),
      ),
    );
  }
}
