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
