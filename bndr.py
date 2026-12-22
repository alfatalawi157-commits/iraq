import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

void main() {
  runApp(const BandarStoreApp());
}

// لوحة ألوان بندر ستور المعتمدة
class AppColors {
  static const Color primaryDarkBlue = Color(0xFF0F172A);
  static const Color secondaryBlue = Color(0xFF1E293B);
  static const Color vipGold = Color(0xFFD4AF37);
  static const Color vipGoldDark = Color(0xFF9A7817);
  static const Color backgroundGray = Color(0xFFF1F5F9);
  static const Color cardWhite = Color(0xFFFFFFFF);
  static const Color whatsappGreen = Color(0xFF16A34A);
}

const String kWhatsAppNumber = '9647804378008';

String formatIqd(int amount) {
  return amount.toString().replaceAllMapped(
        RegExp(r'(\d{1,3})(?=(\d{3})+(?!\d))'),
        (Match m) => '${m[1]},',
      );
}

Future<void> openWhatsApp(BuildContext context, String message) async {
  final uri = Uri.parse(
    'https://wa.me/$kWhatsAppNumber?text=${Uri.encodeComponent(message)}',
  );
  final launched = await launchUrl(uri, mode: LaunchMode.externalApplication);
  if (!launched && context.mounted) {
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text('تعذر فتح واتساب على هذا الجهاز')),
    );
  }
}

class PackageVariant {
  final String id;
  final String duration; // شهري | سنوي
  final String durationKey; // monthly | annual
  final int price;

  const PackageVariant({
    required this.id,
    required this.duration,
    required this.durationKey,
    required this.price,
  });
}

class VipPackage {
  final String id;
  final String title;
  final String tierLabel;
  final String imageAsset;
  final List<String> features;
  final bool isPopular;
  final List<PackageVariant> variants;

  const VipPackage({
    required this.id,
    required this.title,
    required this.tierLabel,
    required this.imageAsset,
    required this.features,
    required this.variants,
    this.isPopular = false,
  });
}

class CartItem {
  final String id;
  final String title;
  final String duration;
  final int price;
  final String imageAsset;
  int quantity;

  CartItem({
    required this.id,
    required this.title,
    required this.duration,
    required this.price,
    required this.imageAsset,
    this.quantity = 1,
  });
}

const List<VipPackage> kPackages = [
  VipPackage(
    id: 'fares',
    title: 'VIP فارس',
    tierLabel: 'اشتراك خاص',
    imageAsset: 'assets/images/fares.jpg',
    features: [
      'اشتراك مرن بخيار شهري أو سنوي',
      'تصفح سريع بدون إعلانات ودعم مباشر',
      'أولوية في العروض والتجهيز الخاص',
    ],
    variants: [
      PackageVariant(
        id: 'fares-monthly',
        duration: 'شهري',
        durationKey: 'monthly',
        price: 20000,
      ),
      PackageVariant(
        id: 'fares-annual',
        duration: 'سنوي',
        durationKey: 'annual',
        price: 240000,
      ),
    ],
  ),
  VipPackage(
    id: 'liwa',
    title: 'لواء VIP',
    tierLabel: 'الفئة العليا',
    imageAsset: 'assets/images/liwa.jpg',
    isPopular: true,
    features: [
      'اشتراك مرن بخيار شهري أو سنوي',
      'أعلى أولوية في الدعم والطلبات والتوصيل',
      'وصول شامل لكافة المزايا والهدايا الحصرية',
    ],
    variants: [
      PackageVariant(
        id: 'liwa-monthly',
        duration: 'شهري',
        durationKey: 'monthly',
        price: 65000,
      ),
      PackageVariant(
        id: 'liwa-annual',
        duration: 'سنوي',
        durationKey: 'annual',
        price: 780000,
      ),
    ],
  ),
];

class BandarStoreApp extends StatelessWidget {
  const BandarStoreApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'بندر ستور',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        scaffoldBackgroundColor: AppColors.backgroundGray,
        primaryColor: AppColors.primaryDarkBlue,
        colorScheme: ColorScheme.fromSeed(
          seedColor: AppColors.primaryDarkBlue,
          secondary: AppColors.vipGold,
        ),
        fontFamily: 'Tajawal',
        appBarTheme: const AppBarTheme(
          backgroundColor: AppColors.primaryDarkBlue,
          foregroundColor: Colors.white,
          centerTitle: true,
          elevation: 0,
        ),
      ),
      home: const Directionality(
        textDirection: TextDirection.rtl,
        child: HomeScreen(),
      ),
    );
  }
}

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final List<CartItem> _cart = [];
  String _durationFilter = 'all'; // all | monthly | annual
  final Map<String, String> _selectedVariants = {
    'fares': 'fares-monthly',
    'liwa': 'liwa-monthly',
  };

  int get _cartCount => _cart.fold(0, (sum, item) => sum + item.quantity);

  void _addToCart(VipPackage pkg, PackageVariant variant) {
    setState(() {
      final index = _cart.indexWhere((item) => item.id == variant.id);
      if (index >= 0) {
        _cart[index].quantity += 1;
      } else {
        _cart.add(
          CartItem(
            id: variant.id,
            title: '${pkg.title} (${variant.duration})',
            duration: variant.duration,
            price: variant.price,
            imageAsset: pkg.imageAsset,
          ),
        );
      }
    });

    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        backgroundColor: AppColors.primaryDarkBlue,
        content: Text(
          'تمت إضافة "${pkg.title} (${variant.duration})" إلى السلة',
          style: const TextStyle(color: AppColors.vipGold),
        ),
        duration: const Duration(seconds: 2),
      ),
    );
  }

  void _openCart() {
    Navigator.push(
      context,
      MaterialPageRoute(
        builder: (_) => Directionality(
          textDirection: TextDirection.rtl,
          child: CartScreen(
            cartItems: _cart,
            onChanged: () => setState(() {}),
          ),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text(
          'بندر ستور',
          style: TextStyle(fontWeight: FontWeight.bold, color: AppColors.vipGold),
        ),
        actions: [
          Stack(
            alignment: Alignment.center,
            children: [
              IconButton(
                icon: const Icon(Icons.shopping_bag_outlined, color: AppColors.vipGold),
                onPressed: _openCart,
              ),
              if (_cartCount > 0)
                Positioned(
                  right: 6,
                  top: 8,
                  child: Container(
                    padding: const EdgeInsets.all(4),
                    decoration: const BoxDecoration(
                      color: Colors.redAccent,
                      shape: BoxShape.circle,
                    ),
                    child: Text(
                      '$_cartCount',
                      style: const TextStyle(fontSize: 10, color: Colors.white),
                    ),
                  ),
                ),
            ],
          ),
        ],
      ),
      floatingActionButton: FloatingActionButton.extended(
        backgroundColor: AppColors.whatsappGreen,
        foregroundColor: Colors.white,
        onPressed: () => openWhatsApp(
          context,
          'مرحباً فريق دعم بندر ستور، أرغب بالتواصل مع الدعم المباشر.',
        ),
        icon: const Icon(Icons.chat_outlined),
        label: const Text(
          'الدعم المباشر',
          style: TextStyle(fontWeight: FontWeight.bold),
        ),
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 16, 16, 96),
        children: [
          // بنر الترحيب الفاخر
          Container(
            padding: const EdgeInsets.all(20),
            decoration: BoxDecoration(
              gradient: const LinearGradient(
                colors: [AppColors.primaryDarkBlue, AppColors.secondaryBlue],
                begin: Alignment.topRight,
                end: Alignment.bottomLeft,
              ),
              borderRadius: BorderRadius.circular(16),
              border: Border.all(color: AppColors.vipGold.withOpacity(0.5)),
            ),
            child: const Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Icon(Icons.workspace_premium, color: AppColors.vipGold, size: 28),
                    SizedBox(width: 8),
                    Text(
                      'عضوية VIP الحصرية',
                      style: TextStyle(
                        color: AppColors.vipGold,
                        fontSize: 20,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                  ],
                ),
                SizedBox(height: 8),
                Text(
                  'اختر بين اشتراك VIP فارس أو لواء VIP بمدة شهرية أو سنوية بالدينار العراقي.',
                  style: TextStyle(color: Colors.white70, fontSize: 14),
                ),
              ],
            ),
          ),
          const SizedBox(height: 20),

          // تصفية الباقات حسب المدة
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              const Text(
                'اختر باقتك المناسبة',
                style: TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                  color: AppColors.primaryDarkBlue,
                ),
              ),
              SegmentedButton<String>(
                segments: const [
                  ButtonSegment(value: 'all', label: Text('الكل')),
                  ButtonSegment(value: 'monthly', label: Text('شهري')),
                  ButtonSegment(value: 'annual', label: Text('سنوي')),
                ],
                selected: {_durationFilter},
                onSelectionChanged: (selection) {
                  setState(() => _durationFilter = selection.first);
                },
              ),
            ],
          ),
          const SizedBox(height: 16),

          ...kPackages.map((pkg) => _buildPackageCard(pkg)),
        ],
      ),
    );
  }

  Widget _buildPackageCard(VipPackage pkg) {
    PackageVariant activeVariant;
    if (_durationFilter == 'monthly') {
      activeVariant = pkg.variants.firstWhere((v) => v.durationKey == 'monthly');
    } else if (_durationFilter == 'annual') {
      activeVariant = pkg.variants.firstWhere((v) => v.durationKey == 'annual');
    } else {
      final selectedId = _selectedVariants[pkg.id];
      activeVariant = pkg.variants.firstWhere(
        (v) => v.id == selectedId,
        orElse: () => pkg.variants.first,
      );
    }

    return Container(
      margin: const EdgeInsets.only(bottom: 16),
      decoration: BoxDecoration(
        color: AppColors.cardWhite,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(
          color: pkg.isPopular ? AppColors.vipGold : Colors.grey.shade300,
          width: pkg.isPopular ? 2 : 1,
        ),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.05),
            blurRadius: 10,
            offset: const Offset(0, 4),
          ),
        ],
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          // صورة الباقة
          ClipRRect(
            borderRadius: const BorderRadius.vertical(top: Radius.circular(14)),
            child: AspectRatio(
              aspectRatio: 4 / 3,
              child: Container(
                color: const Color(0xFF0C0E12),
                child: Image.asset(
                  pkg.imageAsset,
                  fit: BoxFit.contain,
                  errorBuilder: (_, __, ___) => Center(
                    child: Column(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        const Icon(Icons.workspace_premium,
                            color: AppColors.vipGold, size: 48),
                        const SizedBox(height: 8),
                        Text(
                          pkg.title,
                          style: const TextStyle(
                            color: Colors.white,
                            fontWeight: FontWeight.bold,
                            fontSize: 16,
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
            ),
          ),

          Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  '${activeVariant.duration} · ${pkg.tierLabel}',
                  style: TextStyle(
                    fontSize: 12,
                    fontWeight: FontWeight.bold,
                    color: pkg.isPopular ? AppColors.vipGoldDark : Colors.grey.shade600,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  pkg.title,
                  style: const TextStyle(
                    fontSize: 20,
                    fontWeight: FontWeight.bold,
                    color: AppColors.primaryDarkBlue,
                  ),
                ),
                if (_durationFilter == 'all') ...[
                  const SizedBox(height: 10),
                  Wrap(
                    spacing: 8,
                    children: pkg.variants.map((variant) {
                      final isSelected = activeVariant.id == variant.id;
                      return ChoiceChip(
                        label: Text(variant.duration),
                        selected: isSelected,
                        selectedColor: AppColors.primaryDarkBlue,
                        labelStyle: TextStyle(
                          color: isSelected ? AppColors.vipGold : AppColors.primaryDarkBlue,
                          fontWeight: FontWeight.bold,
                        ),
                        onSelected: (_) {
                          setState(() => _selectedVariants[pkg.id] = variant.id);
                        },
                      );
                    }).toList(),
                  ),
                ],
                const SizedBox(height: 10),
                Text(
                  '${formatIqd(activeVariant.price)} IQD / ${activeVariant.duration}',
                  style: const TextStyle(
                    fontSize: 22,
                    fontWeight: FontWeight.bold,
                    color: AppColors.vipGoldDark,
                  ),
                ),
                const Divider(height: 24),
                ...pkg.features.map(
                  (feature) => Padding(
                    padding: const EdgeInsets.only(bottom: 8),
                    child: Row(
                      children: [
                        const Icon(Icons.check, color: AppColors.primaryDarkBlue, size: 18),
                        const SizedBox(width: 8),
                        Expanded(child: Text(feature, style: const TextStyle(fontSize: 14))),
                      ],
                    ),
                  ),
                ),
                const SizedBox(height: 12),
                SizedBox(
                  width: double.infinity,
                  child: ElevatedButton(
                    style: ElevatedButton.styleFrom(
                      backgroundColor:
                          pkg.isPopular ? AppColors.vipGold : AppColors.primaryDarkBlue,
                      foregroundColor:
                          pkg.isPopular ? AppColors.primaryDarkBlue : Colors.white,
                      padding: const EdgeInsets.symmetric(vertical: 14),
                      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                    ),
                    onPressed: () => _addToCart(pkg, activeVariant),
                    child: const Text(
                      'اشترك الآن',
                      style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                    ),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class CartScreen extends StatefulWidget {
  final List<CartItem> cartItems;
  final VoidCallback onChanged;

  const CartScreen({
    super.key,
    required this.cartItems,
    required this.onChanged,
  });

  @override
  State<CartScreen> createState() => _CartScreenState();
}

class _CartScreenState extends State<CartScreen> {
  final _nameController = TextEditingController();
  final _phoneController = TextEditingController();
  final _cityController = TextEditingController();

  int get _totalPrice =>
      widget.cartItems.fold(0, (sum, item) => sum + (item.price * item.quantity));

  @override
  void dispose() {
    _nameController.dispose();
    _phoneController.dispose();
    _cityController.dispose();
    super.dispose();
  }

  void _confirmOrder() {
    final name = _nameController.text.trim();
    final phone = _phoneController.text.trim();

    if (name.isEmpty || phone.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('يرجى إدخال الاسم ورقم الهاتف لإتمام الاشتراك')),
      );
      return;
    }

    final orderNumber = '#BS-${DateTime.now().millisecondsSinceEpoch % 10000}';
    final total = _totalPrice;

    showDialog(
      context: context,
      builder: (_) => Directionality(
        textDirection: TextDirection.rtl,
        child: AlertDialog(
          title: const Text('تم استلام طلبك بنجاح!'),
          content: Text(
            'رقم الطلب: $orderNumber\nشكراً لك $name.\nسيتم التواصل معك على الرقم $phone لتفعيل اشتراك VIP بقيمة ${formatIqd(total)} IQD.',
          ),
          actions: [
            TextButton(
              onPressed: () {
                openWhatsApp(
                  context,
                  'مرحباً بندر ستور، أرجو تفعيل طلبي رقم $orderNumber باسم $name بقيمة ${formatIqd(total)} IQD.',
                );
              },
              child: const Text('تأكيد عبر واتساب'),
            ),
            ElevatedButton(
              style: ElevatedButton.styleFrom(
                backgroundColor: AppColors.primaryDarkBlue,
                foregroundColor: Colors.white,
              ),
              onPressed: () {
                widget.cartItems.clear();
                widget.onChanged();
                Navigator.pop(context);
                Navigator.pop(context);
              },
              child: const Text('حسناً'),
            ),
          ],
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('سلة الاشتراكات')),
      body: widget.cartItems.isEmpty
          ? const Center(
              child: Text(
                'السلة فارغة حالياً',
                style: TextStyle(fontSize: 18, color: Colors.grey),
              ),
            )
          : ListView(
              padding: const EdgeInsets.all(16),
              children: [
                ...widget.cartItems.asMap().entries.map((entry) {
                  final idx = entry.key;
                  final item = entry.value;
                  return Card(
                    margin: const EdgeInsets.only(bottom: 10),
                    child: ListTile(
                      leading: Container(
                        width: 44,
                        height: 44,
                        decoration: BoxDecoration(
                          color: const Color(0xFF0C0E12),
                          borderRadius: BorderRadius.circular(8),
                        ),
                        child: Image.asset(
                          item.imageAsset,
                          fit: BoxFit.contain,
                          errorBuilder: (_, __, ___) => const Icon(
                            Icons.workspace_premium,
                            color: AppColors.vipGold,
                          ),
                        ),
                      ),
                      title: Text(
                        item.title,
                        style: const TextStyle(fontWeight: FontWeight.bold),
                      ),
                      subtitle: Text('${formatIqd(item.price * item.quantity)} IQD'),
                      trailing: Row(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          IconButton(
                            icon: const Icon(Icons.remove_circle_outline),
                            onPressed: () {
                              setState(() {
                                if (item.quantity > 1) {
                                  item.quantity -= 1;
                                } else {
                                  widget.cartItems.removeAt(idx);
                                }
                              });
                              widget.onChanged();
                            },
                          ),
                          Text('${item.quantity}',
                              style: const TextStyle(fontWeight: FontWeight.bold)),
                          IconButton(
                            icon: const Icon(Icons.add_circle_outline),
                            onPressed: () {
                              setState(() => item.quantity += 1);
                              widget.onChanged();
                            },
                          ),
                        ],
                      ),
                    ),
                  );
                }),
                const Divider(height: 32),
                Text(
                  'المجموع الكلي: ${formatIqd(_totalPrice)} IQD',
                  style: const TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                    color: AppColors.primaryDarkBlue,
                  ),
                ),
                const SizedBox(height: 16),
                TextField(
                  controller: _nameController,
                  decoration: const InputDecoration(
                    labelText: 'الاسم الكامل',
                    border: OutlineInputBorder(),
                    filled: true,
                    fillColor: Colors.white,
                  ),
                ),
                const SizedBox(height: 12),
                TextField(
                  controller: _phoneController,
                  keyboardType: TextInputType.phone,
                  decoration: const InputDecoration(
                    labelText: 'رقم الهاتف (واتساب)',
                    border: OutlineInputBorder(),
                    filled: true,
                    fillColor: Colors.white,
                  ),
                ),
                const SizedBox(height: 12),
                TextField(
                  controller: _cityController,
                  decoration: const InputDecoration(
                    labelText: 'المحافظة / المدينة (اختياري)',
                    border: OutlineInputBorder(),
                    filled: true,
                    fillColor: Colors.white,
                  ),
                ),
                const SizedBox(height: 20),
                SizedBox(
                  width: double.infinity,
                  child: ElevatedButton(
                    style: ElevatedButton.styleFrom(
                      backgroundColor: AppColors.vipGold,
                      foregroundColor: AppColors.primaryDarkBlue,
                      padding: const EdgeInsets.symmetric(vertical: 14),
                    ),
                    onPressed: _confirmOrder,
                    child: const Text(
                      'تأكيد الاشتراك',
                      style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                    ),
                  ),
                ),
              ],
            ),
    );
  }
}
