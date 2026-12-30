# Cấu hình latexmk chuẩn cho dự án LaTeX Book Styles
$pdf_mode = 4;   # LuaLaTeX, máy biên dịch duy nhất của gói style
$out_dir = 'build';
$aux_dir = 'build';
$recorder = 1;
$interaction = 'nonstopmode';
$halt_on_error = 1;

# Tự động thêm src/ và các thư mục con vào TEXINPUTS và LUAINPUTS
ensure_path('TEXINPUTS', './src//', './examples//', '../../../core//');
ensure_path('LUAINPUTS', './src/lua//', './src//');

# Chỉ mục phải qua igm-index.lua; makeindex thường sinh .ind mà gói không đọc được.
# latexmk chuyển vào thư mục build trước khi gọi, nên phải dùng đường dẫn tuyệt đối.
use Cwd ();
my $igm_script = Cwd::getcwd() . '/src/lua/igm-index.lua';
$makeindex = 'internal igm_index %S %D';
sub igm_index { return system('texlua', $igm_script, $_[0], '-o', $_[1]); }
