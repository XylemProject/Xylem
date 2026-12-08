-- bench2 harness: Lua (PUC, Tier I, float-sum). Protocol and policy: xylem/bench2/driver.py.
-- lua bench2_harness.lua <port.lua | @identity | @light | @heavy> <function> <arity>
-- Clock: os.clock is CRT clock() (wall time, 1 ms ticks on Windows); runs are ~200 ms, so a tick is <= 0.5 %.

function xylem_bench_identity(x) return x end
function xylem_bench_light(x) return x + 1.0 end
function xylem_bench_heavy(x)
  for _ = 1, 64 do x = x * 1.0000001 + 0.5 end
  return x
end

local sel, name = arg[1], arg[2]
local fn
if sel:sub(1, 1) == "@" then
  fn = _G["xylem_bench_" .. sel:sub(2)]
else
  dofile(sel)
  fn = _G[name]
end
assert(type(fn) == "function", "function not found: " .. tostring(name))

local function bench2_scalar(cases, loops)
  local acc = 0.0
  local t0 = os.clock()
  for _ = 1, loops do
    for c = 1, #cases do
      local a = cases[c]
      acc = acc + fn(table.unpack(a, 1, a.n))
    end
  end
  return (os.clock() - t0) * 1e9, acc
end

local function bench2_multi(cases, loops)
  local acc = 0.0
  local t0 = os.clock()
  for _ = 1, loops do
    for c = 1, #cases do
      local a = cases[c]
      local r = table.pack(fn(table.unpack(a, 1, a.n)))
      if r.n == 1 and type(r[1]) == "table" then r = r[1]; r.n = #r end
      for k = 1, r.n do acc = acc + r[k] end
    end
  end
  return (os.clock() - t0) * 1e9, acc
end

local function results(a)
  local r = table.pack(fn(table.unpack(a, 1, a.n)))
  if r.n == 1 and type(r[1]) == "table" then r = r[1]; r.n = #r end
  return r
end

local function fmt(v) return string.format("%.17g", v) end

local cases, bench = {}, bench2_scalar
while true do
  local line = io.read("l")
  if not line then break end
  local f = {}
  for w in line:gmatch("%S+") do f[#f + 1] = w end
  if #f > 0 then
    local ok, err = pcall(function()
      if f[1] == "quit" then os.exit(0) end
      if f[1] == "cases" then
        cases = {}
        for c = 1, tonumber(f[2]) do
          local row = { n = 0 }
          for w in io.read("l"):gmatch("%S+") do row.n = row.n + 1; row[row.n] = tonumber(w) + 0.0 end
          cases[c] = row
        end
        local multi = false
        if #cases > 0 then
          local r = table.pack(fn(table.unpack(cases[1], 1, cases[1].n)))
          multi = r.n > 1 or type(r[1]) == "table"
        end
        bench = multi and bench2_multi or bench2_scalar
        io.write("ok\n")
      elseif f[1] == "call" then
        local r = results(cases[tonumber(f[2]) + 1])
        local parts = {}
        for k = 1, r.n do parts[k] = fmt(r[k]) end
        io.write("ok " .. r.n .. " " .. table.concat(parts, " ") .. "\n")
      elseif f[1] == "bench2" then
        local ns, acc = bench(cases, math.tointeger(tonumber(f[2])))
        io.write(string.format("ok %d %s\n", math.floor(ns + 0.5), fmt(acc)))
      else
        io.write("err unknown request\n")
      end
    end)
    if not ok then io.write("err " .. tostring(err):gsub("\n", " ") .. "\n") end
    io.flush()
  end
end
