-- Run at project root: texlua build.lua [build|watch|clean|distclean|check]
local target = arg[1] or 'build'
local main = 'emil-and-the-midnight-express.ltx'
local cmds = {build='-lualatex',watch='-lualatex -pvc',clean='-c',distclean='-C'}
if target == 'check' then
  for n = 1,80 do
    local path = string.format('chapters/ch%02d.ltx',n)
    local f = assert(io.open(path,'r'),path); local s=f:read('*a'); f:close()
    assert(s:find('\\EmilChapter{',1,true),path..': no chapter heading')
  end
  local f = assert(io.open('cover.jpg','rb')); assert(f:read(2)=='\255\216','not a JPEG'); f:close()
  print('All 80 chapter files and JPEG cover present.')
elseif cmds[target] then
  local ok,_,code=os.execute('latexmk '..cmds[target]..' '..main)
  if type(ok)=='number' then os.exit(ok==0 and 0 or 1) end
  os.exit(ok and 0 or (code or 1))
else
  io.stderr:write('Unknown target: '..target..'\n'); os.exit(2)
end
