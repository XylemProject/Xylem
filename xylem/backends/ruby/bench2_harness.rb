# bench2 harness: Ruby (Tier I, float-sum). Protocol and policy: xylem/bench2/driver.py.
# ruby bench2_harness.rb <port.rb | @identity | @light | @heavy> <function> <arity>
# Records RubyVM::YJIT.enabled? on stderr: if it is on, the JIT warm-up rule applies (v2 §7).

def xylem_bench_identity(x) = x
def xylem_bench_light(x) = x + 1.0
def xylem_bench_heavy(x)
  64.times { x = x * 1.0000001 + 0.5 }
  x
end

sel, name = ARGV[0], ARGV[1]
if sel.start_with?("@")
  FN = method(:"xylem_bench_#{sel[1..]}")
else
  load sel
  FN = method(name.to_sym)
end
$stderr.puts("yjit=#{defined?(RubyVM::YJIT) && RubyVM::YJIT.enabled? ? 'on' : 'off'}")
$stdout.sync = true

def now_ns = Process.clock_gettime(Process::CLOCK_MONOTONIC, :nanosecond)

def bench2_scalar(cases, loops)
  acc = 0.0
  t0 = now_ns
  loops.times do
    cases.each { |a| acc += FN.call(*a) }
  end
  [now_ns - t0, acc]
end

def bench2_multi(cases, loops)
  acc = 0.0
  t0 = now_ns
  loops.times do
    cases.each { |a| FN.call(*a).each { |x| acc += x } }
  end
  [now_ns - t0, acc]
end

cases = []
multi = false
while (line = $stdin.gets)
  f = line.split
  next if f.empty?
  begin
    case f[0]
    when "quit" then break
    when "cases"
      cases = Array.new(f[1].to_i) { $stdin.gets.split.map { |w| Float(w) } }
      multi = !cases.empty? && FN.call(*cases[0]).is_a?(Array)
      puts "ok"
    when "call"
      r = FN.call(*cases[f[1].to_i])
      vals = r.is_a?(Array) ? r : [r]
      puts "ok #{vals.size} #{vals.map { |v| Float(v).to_s }.join(' ')}"
    when "bench2"
      ns, acc = multi ? bench2_multi(cases, f[1].to_i) : bench2_scalar(cases, f[1].to_i)
      puts "ok #{ns} #{acc}"
    else
      puts "err unknown request"
    end
  rescue StandardError => e
    puts "err #{e.message.tr("\n", ' ')}"
  end
end
