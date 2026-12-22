import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

void main() => runApp(const BandarStoreApp());

class BandarStoreApp extends StatelessWidget {
  const BandarStoreApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'بندر ستور',
      theme: ThemeData(primarySwatch: Colors.blue),
      home: const StoreHomePage(),
    );
  }
}

class StoreHomePage extends StatelessWidget {
  const StoreHomePage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('بندر ستور')),
      body: Center(
        child: Column(
          children: [
            const Padding(
              padding: EdgeInsets.all(16.0),
              child: Text(
                'عضوية VIP الحصرية',
                style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold),
              ),
            ),
            const Text('اشتراك شهري: 20,000 IQD'),
            const SizedBox(height: 20),
            const Text('اشتراك سنوي: 200,000 IQD'),
            const SizedBox(height: 30),
            ElevatedButton(
              onPressed: () {
                // الانتقال لصفحة السلة
              },
              child: const Text('طلب الاشتراك'),
            ),
          ],
        ),
      ),
      bottomNavigationBar: BottomNavigationBar(
        items: const [
          BottomNavigationBarItem(
              icon: Icon(Icons.home), label: 'الرئيسية'),
          BottomNavigationBarItem(
              icon: Icon(Icons.apps), label: 'الباقات'),
          BottomNavigationBarItem(
              icon: Icon(Icons.star), label: 'المزايا'),
          BottomNavigationBarItem(
              icon: Icon(Icons.shopping_cart), label: 'الطلبات'),
        ],
      ),
    );
  }
}
