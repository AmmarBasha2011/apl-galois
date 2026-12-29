Last updated: 2026-12-06

# مكتبة galois للغة APL

مكتبة galois للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `galois`.

## التثبيت

```
عمار مكتبة تحميل galois
```

أو من داخل مشروعك:

```apl
استورد galois
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `galois`، فلازم تكون متسطبة:

```
pip install galois
```

## الكلمات اللي بتضيفها

**145 عنصراً عربياً** (الدوال: 145، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جالويس_BCH` | `galois.BCH` | دالة |
| `جالويس_BCH_ديتيكت` | `galois.BCH.detect` | دالة |
| `جالويس_BCH_ديكود` | `galois.BCH.decode` | دالة |
| `جالويس_BCH_ينكود` | `galois.BCH.encode` | دالة |
| `جالويس_FLFSR` | `galois.FLFSR` | دالة |
| `جالويس_FLFSR_إلى_جالويس_لفسر` | `galois.FLFSR.to_galois_lfsr` | دالة |
| `جالويس_FLFSR_تابس` | `galois.FLFSR.Taps` | دالة |
| `جالويس_FLFSR_ريسيت` | `galois.FLFSR.reset` | دالة |
| `جالويس_FLFSR_ستيب` | `galois.FLFSR.step` | دالة |
| `جالويس_GF` | `galois.GF` | دالة |
| `جالويس_GF2` | `galois.GF2` | دالة |
| `جالويس_GLFSR` | `galois.GLFSR` | دالة |
| `جالويس_GLFSR_إلى_فيبوناكسي_لفسر` | `galois.GLFSR.to_fibonacci_lfsr` | دالة |
| `جالويس_GLFSR_تابس` | `galois.GLFSR.Taps` | دالة |
| `جالويس_GLFSR_ريسيت` | `galois.GLFSR.reset` | دالة |
| `جالويس_GLFSR_ستيب` | `galois.GLFSR.step` | دالة |
| `جالويس_ار_كوبريم` | `galois.are_coprime` | دالة |
| `جالويس_اري` | `galois.Array` | دالة |
| `جالويس_اري_استيب` | `galois.Array.astype` | دالة |
| `جالويس_اري_ريبر` | `galois.Array.repr` | دالة |
| `جالويس_اري_زيروس` | `galois.Array.Zeros` | دالة |
| `جالويس_اري_عشوائي` | `galois.Array.Random` | دالة |
| `جالويس_اري_كومبيل` | `galois.Array.compile` | دالة |
| `جالويس_اري_مدى` | `galois.Array.Range` | دالة |
| `جالويس_اري_ونيس` | `galois.Array.Ones` | دالة |
| `جالويس_اري_يدينتيتي` | `galois.Array.Identity` | دالة |
| `جالويس_التالي_بريم` | `galois.next_prime` | دالة |
| `جالويس_برود` | `galois.prod` | دالة |
| `جالويس_بريف_بريم` | `galois.prev_prime` | دالة |
| `جالويس_بريميتيف_بولي` | `galois.primitive_poly` | دالة |
| `جالويس_بريميتيف_بوليس` | `galois.primitive_polys` | دالة |
| `جالويس_بريميتيف_روت` | `galois.primitive_root` | دالة |
| `جالويس_بريميتيف_روتس` | `galois.primitive_roots` | دالة |
| `جالويس_بريميتيف_يليمينت` | `galois.primitive_element` | دالة |
| `جالويس_بريميتيف_يليمينتس` | `galois.primitive_elements` | دالة |
| `جالويس_بريميس` | `galois.primes` | دالة |
| `جالويس_برينتوبتيونس` | `galois.printoptions` | دالة |
| `جالويس_بولارد_ب_1` | `galois.pollard_p1` | دالة |
| `جالويس_بولارد_رهو` | `galois.pollard_rho` | دالة |
| `جالويس_بولي` | `galois.Poly` | دالة |
| `جالويس_بولي_اعكس` | `galois.Poly.reverse` | دالة |
| `جالويس_بولي_ديجريس` | `galois.Poly.Degrees` | دالة |
| `جالويس_بولي_ديريفاتيف` | `galois.Poly.derivative` | دالة |
| `جالويس_بولي_روتس` | `galois.Poly.Roots` | دالة |
| `جالويس_بولي_روتس_2` | `galois.Poly.roots` | دالة |
| `جالويس_بولي_زيرو` | `galois.Poly.Zero` | دالة |
| `جالويس_بولي_سكوار_فري_فاكتورس` | `galois.Poly.square_free_factors` | دالة |
| `جالويس_بولي_صحيح` | `galois.Poly.Int` | دالة |
| `جالويس_بولي_عشوائي` | `galois.Poly.Random` | دالة |
| `جالويس_بولي_فاكتورس` | `galois.Poly.factors` | دالة |
| `جالويس_بولي_كويفيسينتس` | `galois.Poly.coefficients` | دالة |
| `جالويس_بولي_ليك` | `galois.Poly.Like` | دالة |
| `جالويس_بولي_مميز_ديجري_فاكتورس` | `galois.Poly.distinct_degree_factors` | دالة |
| `جالويس_بولي_نص` | `galois.Poly.Str` | دالة |
| `جالويس_بولي_هل_بريميتيف` | `galois.Poly.is_primitive` | دالة |
| `جالويس_بولي_هل_سكوار_فري` | `galois.Poly.is_square_free` | دالة |
| `جالويس_بولي_هل_كونوي` | `galois.Poly.is_conway` | دالة |
| `جالويس_بولي_هل_كونوي_كونسيستينت` | `galois.Poly.is_conway_consistent` | دالة |
| `جالويس_بولي_هل_يريدوسيبل` | `galois.Poly.is_irreducible` | دالة |
| `جالويس_بولي_واحد` | `galois.Poly.One` | دالة |
| `جالويس_بولي_يدينتيتي` | `galois.Poly.Identity` | دالة |
| `جالويس_بولي_يكوال_ديجري_فاكتورس` | `galois.Poly.equal_degree_factors` | دالة |
| `جالويس_بيرفيكت_بوير` | `galois.perfect_power` | دالة |
| `جالويس_بيرليكامب_ماسي` | `galois.berlekamp_massey` | دالة |
| `جالويس_تريال_ديفيسيون` | `galois.trial_division` | دالة |
| `جالويس_توتاتيفيس` | `galois.totatives` | دالة |
| `جالويس_جاكوبي_سيمبول` | `galois.jacobi_symbol` | دالة |
| `جالويس_جكد` | `galois.gcd` | دالة |
| `جالويس_جلب_برينتوبتيونس` | `galois.get_printoptions` | دالة |
| `جالويس_ديفيسور_سيجما` | `galois.divisor_sigma` | دالة |
| `جالويس_ديفيسورس` | `galois.divisors` | دالة |
| `جالويس_ريد_سولومون` | `galois.ReedSolomon` | دالة |
| `جالويس_ريد_سولومون_ديتيكت` | `galois.ReedSolomon.detect` | دالة |
| `جالويس_ريد_سولومون_ديكود` | `galois.ReedSolomon.decode` | دالة |
| `جالويس_ريد_سولومون_ينكود` | `galois.ReedSolomon.encode` | دالة |
| `جالويس_ضبط_برينتوبتيونس` | `galois.set_printoptions` | دالة |
| `جالويس_عشوائي_بريم` | `galois.random_prime` | دالة |
| `جالويس_فاكتورس` | `galois.factors` | دالة |
| `جالويس_فيرمات_بريماليتي_تيست` | `galois.fermat_primality_test` | دالة |
| `جالويس_فيلد` | `galois.Field` | دالة |
| `جالويس_فيلد_اري` | `galois.FieldArray` | دالة |
| `جالويس_فيلد_اري_اديتيف_وردير` | `galois.FieldArray.additive_order` | دالة |
| `جالويس_فيلد_اري_اريثميتيك_تابل` | `galois.FieldArray.arithmetic_table` | دالة |
| `جالويس_فيلد_اري_بريميتيف_روت_من_ونيتي` | `galois.FieldArray.primitive_root_of_unity` | دالة |
| `جالويس_فيلد_اري_بريميتيف_روتس_من_ونيتي` | `galois.FieldArray.primitive_roots_of_unity` | دالة |
| `جالويس_فيلد_اري_بلو_ديكومبوس` | `galois.FieldArray.plu_decompose` | دالة |
| `جالويس_فيلد_اري_تشاراكتيريستيك_بولي` | `galois.FieldArray.characteristic_poly` | دالة |
| `جالويس_فيلد_اري_رو_ريدوك` | `galois.FieldArray.row_reduce` | دالة |
| `جالويس_فيلد_اري_رو_سباك` | `galois.FieldArray.row_space` | دالة |
| `جالويس_فيلد_اري_ريبر` | `galois.FieldArray.repr` | دالة |
| `جالويس_فيلد_اري_ريبر_تابل` | `galois.FieldArray.repr_table` | دالة |
| `جالويس_فيلد_اري_زيروس` | `galois.FieldArray.Zeros` | دالة |
| `جالويس_فيلد_اري_سجل` | `galois.FieldArray.log` | دالة |
| `جالويس_فيلد_اري_عشوائي` | `galois.FieldArray.Random` | دالة |
| `جالويس_فيلد_اري_فانديرموند` | `galois.FieldArray.Vandermonde` | دالة |
| `جالويس_فيلد_اري_فيكتور` | `galois.FieldArray.Vector` | دالة |
| `جالويس_فيلد_اري_فيكتور_2` | `galois.FieldArray.vector` | دالة |
| `جالويس_فيلد_اري_فيلد_تراك` | `galois.FieldArray.field_trace` | دالة |
| `جالويس_فيلد_اري_فيلد_نورم` | `galois.FieldArray.field_norm` | دالة |
| `جالويس_فيلد_اري_كولومن_سباك` | `galois.FieldArray.column_space` | دالة |
| `جالويس_فيلد_اري_كومبيل` | `galois.FieldArray.compile` | دالة |
| `جالويس_فيلد_اري_لو_ديكومبوس` | `galois.FieldArray.lu_decompose` | دالة |
| `جالويس_فيلد_اري_مدى` | `galois.FieldArray.Range` | دالة |
| `جالويس_فيلد_اري_مولتيبليكاتيف_وردير` | `galois.FieldArray.multiplicative_order` | دالة |
| `جالويس_فيلد_اري_مينيمال_بولي` | `galois.FieldArray.minimal_poly` | دالة |
| `جالويس_فيلد_اري_نول_سباك` | `galois.FieldArray.null_space` | دالة |
| `جالويس_فيلد_اري_هل_سكوار` | `galois.FieldArray.is_square` | دالة |
| `جالويس_فيلد_اري_ونيس` | `galois.FieldArray.Ones` | دالة |
| `جالويس_فيلد_اري_يدينتيتي` | `galois.FieldArray.Identity` | دالة |
| `جالويس_فيلد_اري_يسار_نول_سباك` | `galois.FieldArray.left_null_space` | دالة |
| `جالويس_كارميتشايل_لامبدا` | `galois.carmichael_lambda` | دالة |
| `جالويس_كث_بريم` | `galois.kth_prime` | دالة |
| `جالويس_كرت` | `galois.crt` | دالة |
| `جالويس_كرونيكير_سيمبول` | `galois.kronecker_symbol` | دالة |
| `جالويس_كونوي_بولي` | `galois.conway_poly` | دالة |
| `جالويس_لاجرانج_بولي` | `galois.lagrange_poly` | دالة |
| `جالويس_لكم` | `galois.lcm` | دالة |
| `جالويس_ليجيندر_سيمبول` | `galois.legendre_symbol` | دالة |
| `جالويس_ماتلاب_بريميتيف_بولي` | `galois.matlab_primitive_poly` | دالة |
| `جالويس_موبيوس` | `galois.mobius` | دالة |
| `جالويس_ميرسين_بريميس` | `galois.mersenne_primes` | دالة |
| `جالويس_ميرسين_يكسبونينتس` | `galois.mersenne_exponents` | دالة |
| `جالويس_ميلير_رابين_بريماليتي_تيست` | `galois.miller_rabin_primality_test` | دالة |
| `جالويس_نت` | `galois.ntt` | دالة |
| `جالويس_نورمال_يليمينت` | `galois.normal_element` | دالة |
| `جالويس_نورمال_يليمينتس` | `galois.normal_elements` | دالة |
| `جالويس_هل_بريم` | `galois.is_prime` | دالة |
| `جالويس_هل_بريم_بوير` | `galois.is_prime_power` | دالة |
| `جالويس_هل_بريميتيف_روت` | `galois.is_primitive_root` | دالة |
| `جالويس_هل_بريميتيف_يليمينت` | `galois.is_primitive_element` | دالة |
| `جالويس_هل_بويرسموث` | `galois.is_powersmooth` | دالة |
| `جالويس_هل_بيرفيكت_بوير` | `galois.is_perfect_power` | دالة |
| `جالويس_هل_سكوار_فري` | `galois.is_square_free` | دالة |
| `جالويس_هل_سموث` | `galois.is_smooth` | دالة |
| `جالويس_هل_سيكليك` | `galois.is_cyclic` | دالة |
| `جالويس_هل_كومبوسيت` | `galois.is_composite` | دالة |
| `جالويس_هل_نورمال_يليمينت` | `galois.is_normal_element` | دالة |
| `جالويس_يجكد` | `galois.egcd` | دالة |
| `جالويس_يروت` | `galois.iroot` | دالة |
| `جالويس_يريدوسيبل_بولي` | `galois.irreducible_poly` | دالة |
| `جالويس_يريدوسيبل_بوليس` | `galois.irreducible_polys` | دالة |
| `جالويس_يسقرت` | `galois.isqrt` | دالة |
| `جالويس_يلوج` | `galois.ilog` | دالة |
| `جالويس_ينت` | `galois.intt` | دالة |
| `جالويس_يولير_في` | `galois.euler_phi` | دالة |
