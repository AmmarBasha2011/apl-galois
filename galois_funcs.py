"""مولّد تلقائياً — مكتبة galois لـ APL.

مكتبة galois للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية galois، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GALOIS_FUNCS = {
    "جالويس_BCH": "galois.BCH",
    "جالويس_BCH_ديتيكت": "galois.BCH.detect",
    "جالويس_BCH_ديكود": "galois.BCH.decode",
    "جالويس_BCH_ينكود": "galois.BCH.encode",
    "جالويس_FLFSR": "galois.FLFSR",
    "جالويس_FLFSR_إلى_جالويس_لفسر": "galois.FLFSR.to_galois_lfsr",
    "جالويس_FLFSR_تابس": "galois.FLFSR.Taps",
    "جالويس_FLFSR_ريسيت": "galois.FLFSR.reset",
    "جالويس_FLFSR_ستيب": "galois.FLFSR.step",
    "جالويس_GF": "galois.GF",
    "جالويس_GF2": "galois.GF2",
    "جالويس_GLFSR": "galois.GLFSR",
    "جالويس_GLFSR_إلى_فيبوناكسي_لفسر": "galois.GLFSR.to_fibonacci_lfsr",
    "جالويس_GLFSR_تابس": "galois.GLFSR.Taps",
    "جالويس_GLFSR_ريسيت": "galois.GLFSR.reset",
    "جالويس_GLFSR_ستيب": "galois.GLFSR.step",
    "جالويس_ار_كوبريم": "galois.are_coprime",
    "جالويس_اري": "galois.Array",
    "جالويس_اري_استيب": "galois.Array.astype",
    "جالويس_اري_ريبر": "galois.Array.repr",
    "جالويس_اري_زيروس": "galois.Array.Zeros",
    "جالويس_اري_عشوائي": "galois.Array.Random",
    "جالويس_اري_كومبيل": "galois.Array.compile",
    "جالويس_اري_مدى": "galois.Array.Range",
    "جالويس_اري_ونيس": "galois.Array.Ones",
    "جالويس_اري_يدينتيتي": "galois.Array.Identity",
    "جالويس_التالي_بريم": "galois.next_prime",
    "جالويس_برود": "galois.prod",
    "جالويس_بريف_بريم": "galois.prev_prime",
    "جالويس_بريميتيف_بولي": "galois.primitive_poly",
    "جالويس_بريميتيف_بوليس": "galois.primitive_polys",
    "جالويس_بريميتيف_روت": "galois.primitive_root",
    "جالويس_بريميتيف_روتس": "galois.primitive_roots",
    "جالويس_بريميتيف_يليمينت": "galois.primitive_element",
    "جالويس_بريميتيف_يليمينتس": "galois.primitive_elements",
    "جالويس_بريميس": "galois.primes",
    "جالويس_برينتوبتيونس": "galois.printoptions",
    "جالويس_بولارد_ب_1": "galois.pollard_p1",
    "جالويس_بولارد_رهو": "galois.pollard_rho",
    "جالويس_بولي": "galois.Poly",
    "جالويس_بولي_اعكس": "galois.Poly.reverse",
    "جالويس_بولي_ديجريس": "galois.Poly.Degrees",
    "جالويس_بولي_ديريفاتيف": "galois.Poly.derivative",
    "جالويس_بولي_روتس": "galois.Poly.Roots",
    "جالويس_بولي_روتس_2": "galois.Poly.roots",
    "جالويس_بولي_زيرو": "galois.Poly.Zero",
    "جالويس_بولي_سكوار_فري_فاكتورس": "galois.Poly.square_free_factors",
    "جالويس_بولي_صحيح": "galois.Poly.Int",
    "جالويس_بولي_عشوائي": "galois.Poly.Random",
    "جالويس_بولي_فاكتورس": "galois.Poly.factors",
    "جالويس_بولي_كويفيسينتس": "galois.Poly.coefficients",
    "جالويس_بولي_ليك": "galois.Poly.Like",
    "جالويس_بولي_مميز_ديجري_فاكتورس": "galois.Poly.distinct_degree_factors",
    "جالويس_بولي_نص": "galois.Poly.Str",
    "جالويس_بولي_هل_بريميتيف": "galois.Poly.is_primitive",
    "جالويس_بولي_هل_سكوار_فري": "galois.Poly.is_square_free",
    "جالويس_بولي_هل_كونوي": "galois.Poly.is_conway",
    "جالويس_بولي_هل_كونوي_كونسيستينت": "galois.Poly.is_conway_consistent",
    "جالويس_بولي_هل_يريدوسيبل": "galois.Poly.is_irreducible",
    "جالويس_بولي_واحد": "galois.Poly.One",
    "جالويس_بولي_يدينتيتي": "galois.Poly.Identity",
    "جالويس_بولي_يكوال_ديجري_فاكتورس": "galois.Poly.equal_degree_factors",
    "جالويس_بيرفيكت_بوير": "galois.perfect_power",
    "جالويس_بيرليكامب_ماسي": "galois.berlekamp_massey",
    "جالويس_تريال_ديفيسيون": "galois.trial_division",
    "جالويس_توتاتيفيس": "galois.totatives",
    "جالويس_جاكوبي_سيمبول": "galois.jacobi_symbol",
    "جالويس_جكد": "galois.gcd",
    "جالويس_جلب_برينتوبتيونس": "galois.get_printoptions",
    "جالويس_ديفيسور_سيجما": "galois.divisor_sigma",
    "جالويس_ديفيسورس": "galois.divisors",
    "جالويس_ريد_سولومون": "galois.ReedSolomon",
    "جالويس_ريد_سولومون_ديتيكت": "galois.ReedSolomon.detect",
    "جالويس_ريد_سولومون_ديكود": "galois.ReedSolomon.decode",
    "جالويس_ريد_سولومون_ينكود": "galois.ReedSolomon.encode",
    "جالويس_ضبط_برينتوبتيونس": "galois.set_printoptions",
    "جالويس_عشوائي_بريم": "galois.random_prime",
    "جالويس_فاكتورس": "galois.factors",
    "جالويس_فيرمات_بريماليتي_تيست": "galois.fermat_primality_test",
    "جالويس_فيلد": "galois.Field",
    "جالويس_فيلد_اري": "galois.FieldArray",
    "جالويس_فيلد_اري_اديتيف_وردير": "galois.FieldArray.additive_order",
    "جالويس_فيلد_اري_اريثميتيك_تابل": "galois.FieldArray.arithmetic_table",
    "جالويس_فيلد_اري_بريميتيف_روت_من_ونيتي": "galois.FieldArray.primitive_root_of_unity",
    "جالويس_فيلد_اري_بريميتيف_روتس_من_ونيتي": "galois.FieldArray.primitive_roots_of_unity",
    "جالويس_فيلد_اري_بلو_ديكومبوس": "galois.FieldArray.plu_decompose",
    "جالويس_فيلد_اري_تشاراكتيريستيك_بولي": "galois.FieldArray.characteristic_poly",
    "جالويس_فيلد_اري_رو_ريدوك": "galois.FieldArray.row_reduce",
    "جالويس_فيلد_اري_رو_سباك": "galois.FieldArray.row_space",
    "جالويس_فيلد_اري_ريبر": "galois.FieldArray.repr",
    "جالويس_فيلد_اري_ريبر_تابل": "galois.FieldArray.repr_table",
    "جالويس_فيلد_اري_زيروس": "galois.FieldArray.Zeros",
    "جالويس_فيلد_اري_سجل": "galois.FieldArray.log",
    "جالويس_فيلد_اري_عشوائي": "galois.FieldArray.Random",
    "جالويس_فيلد_اري_فانديرموند": "galois.FieldArray.Vandermonde",
    "جالويس_فيلد_اري_فيكتور": "galois.FieldArray.Vector",
    "جالويس_فيلد_اري_فيكتور_2": "galois.FieldArray.vector",
    "جالويس_فيلد_اري_فيلد_تراك": "galois.FieldArray.field_trace",
    "جالويس_فيلد_اري_فيلد_نورم": "galois.FieldArray.field_norm",
    "جالويس_فيلد_اري_كولومن_سباك": "galois.FieldArray.column_space",
    "جالويس_فيلد_اري_كومبيل": "galois.FieldArray.compile",
    "جالويس_فيلد_اري_لو_ديكومبوس": "galois.FieldArray.lu_decompose",
    "جالويس_فيلد_اري_مدى": "galois.FieldArray.Range",
    "جالويس_فيلد_اري_مولتيبليكاتيف_وردير": "galois.FieldArray.multiplicative_order",
    "جالويس_فيلد_اري_مينيمال_بولي": "galois.FieldArray.minimal_poly",
    "جالويس_فيلد_اري_نول_سباك": "galois.FieldArray.null_space",
    "جالويس_فيلد_اري_هل_سكوار": "galois.FieldArray.is_square",
    "جالويس_فيلد_اري_ونيس": "galois.FieldArray.Ones",
    "جالويس_فيلد_اري_يدينتيتي": "galois.FieldArray.Identity",
    "جالويس_فيلد_اري_يسار_نول_سباك": "galois.FieldArray.left_null_space",
    "جالويس_كارميتشايل_لامبدا": "galois.carmichael_lambda",
    "جالويس_كث_بريم": "galois.kth_prime",
    "جالويس_كرت": "galois.crt",
    "جالويس_كرونيكير_سيمبول": "galois.kronecker_symbol",
    "جالويس_كونوي_بولي": "galois.conway_poly",
    "جالويس_لاجرانج_بولي": "galois.lagrange_poly",
    "جالويس_لكم": "galois.lcm",
    "جالويس_ليجيندر_سيمبول": "galois.legendre_symbol",
    "جالويس_ماتلاب_بريميتيف_بولي": "galois.matlab_primitive_poly",
    "جالويس_موبيوس": "galois.mobius",
    "جالويس_ميرسين_بريميس": "galois.mersenne_primes",
    "جالويس_ميرسين_يكسبونينتس": "galois.mersenne_exponents",
    "جالويس_ميلير_رابين_بريماليتي_تيست": "galois.miller_rabin_primality_test",
    "جالويس_نت": "galois.ntt",
    "جالويس_نورمال_يليمينت": "galois.normal_element",
    "جالويس_نورمال_يليمينتس": "galois.normal_elements",
    "جالويس_هل_بريم": "galois.is_prime",
    "جالويس_هل_بريم_بوير": "galois.is_prime_power",
    "جالويس_هل_بريميتيف_روت": "galois.is_primitive_root",
    "جالويس_هل_بريميتيف_يليمينت": "galois.is_primitive_element",
    "جالويس_هل_بويرسموث": "galois.is_powersmooth",
    "جالويس_هل_بيرفيكت_بوير": "galois.is_perfect_power",
    "جالويس_هل_سكوار_فري": "galois.is_square_free",
    "جالويس_هل_سموث": "galois.is_smooth",
    "جالويس_هل_سيكليك": "galois.is_cyclic",
    "جالويس_هل_كومبوسيت": "galois.is_composite",
    "جالويس_هل_نورمال_يليمينت": "galois.is_normal_element",
    "جالويس_يجكد": "galois.egcd",
    "جالويس_يروت": "galois.iroot",
    "جالويس_يريدوسيبل_بولي": "galois.irreducible_poly",
    "جالويس_يريدوسيبل_بوليس": "galois.irreducible_polys",
    "جالويس_يسقرت": "galois.isqrt",
    "جالويس_يلوج": "galois.ilog",
    "جالويس_ينت": "galois.intt",
    "جالويس_يولير_في": "galois.euler_phi",
}

GALOIS_CONSTS = {
}

IMPORT_MODULES = ['galois']
IMPORT_CHECK = r"(?<![\w.])(?:galois)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GALOIS_HELP = [
    "# galois - مكتبة galois للغة APL",
]

_GALOIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _galois_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GALOIS_CONSTS:
        return GALOIS_CONSTS[word]
    if word in GALOIS_FUNCS:
        return GALOIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GALOIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GALOIS_TOKEN.sub(_galois_replace, text)
