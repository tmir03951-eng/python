def detail(**kwargs):         ##for kwargs we have to use ** 
    print(kwargs)
    print(type(kwargs))
    
detail(name="key",age=21)



##using for 
def detail(**kwargs): 
    for i,j in kwargs.items():
       print(f'key:{i} and value {j}')
    print(kwargs)
detail(name="imroz",age=20)
        
        
  git config --global user.email tmir03951@gmail.com
  git config --global user.name tmir03951-eng
