import turtle
def save_as_jpg (canvas , filename):

    ...
def drawRectangle (ttl , x , y , width , height):
    ttl . up ()
    ttl . goto (x , y)
    ttl. setheading (0)
    ttl. down ()
    for i in range (2) :
        ttl . forward ( width)
        ttl . right (90)
        ttl . forward (height)
        ttl . right (90)
    ttl . up ()
def drawTrainingle ( ttl , x1 , y1 , x2 , x3 , y3 ) :
    ttl . penup ()
    ttl . goto ( x1 , y1 )
    ttl . pendown ()
    ttl . goto ( x2 , y1 )
    ttl . goto ( x3 , y3 )
    ttl . goto ( x1 , y1 )
    ttl . penup ()
def fillTriangle ( ttl , x1 , y1 , x2 , y2 , x3 , y3 , color ):
    # This assumes color is given as a Hex string vakue .
    ttl . fillcolor ( color )
    ttl . begin_fill ()
    drawTrainingle ( ttl , x1 , x2 , y2 , x3 , y3 )
    ttl . end_fill ()
# set up the screen size (un pixels - 1000 x 1000)
# set the starting point of the turtle (0 , 0)
turtle . setup (1500 , 1000 , 0, 0)
myBlue =  "#003882"
myYellow =  "#FCD647"
myRed =  "#012421"
myGreen =  "#007336"
myWhite =  "#FFFFF"
Joe = turtle . Turtle ()
Joe . screen . colormode (255)
drawRectangle ( Joe , 0, 300 , 600 , 300 )
Joe . goto (0 , 0)
# draw blue triangle+
fillTriangle ( Joe , 0, 0, 0 , 300 , 200 , 300 , myBlue )
# draw yellow triangle 
fillTriangle ( Joe , 0, 0, 200 , 300 , 400 , 300 , myYellow )
# draw red triangle 
fillTriangle ( Joe , 0, 0, 400 , 300 , 600 , 300 , myRed)
# draw white triangle 
fillTriangle ( Joe , 0, 0, 600 , 300 , 600 , 300 , myWhite )
# draw green triangle
fillTriangle ( Joe , 0, 0, 600 , 150 , 600 , 0 , myGreen )
Joe .hideturtle ()
ts = turtle . getscreen ()
tc = ts . getcanvas ()
# creates a postcript iamge file
# substitute your own filename 
tc . postscript ( file =" seychellesFlag . eps ")
# converts to JPEG 
save_as_jpg (tc ," seyvhellesFlag ")
turtle . done ()
   
