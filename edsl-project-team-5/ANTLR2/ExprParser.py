# Generated from Expr.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,17,112,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,1,0,1,0,1,0,1,0,5,0,25,8,0,10,0,12,0,28,
        9,0,4,0,30,8,0,11,0,12,0,31,1,1,5,1,35,8,1,10,1,12,1,38,9,1,1,2,
        1,2,1,2,1,2,1,2,1,3,1,3,1,3,4,3,48,8,3,11,3,12,3,49,1,4,1,4,1,4,
        4,4,55,8,4,11,4,12,4,56,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,67,8,
        5,1,6,1,6,1,6,1,6,3,6,73,8,6,1,7,1,7,1,7,1,7,1,7,3,7,80,8,7,1,7,
        1,7,1,7,3,7,85,8,7,5,7,87,8,7,10,7,12,7,90,9,7,1,7,1,7,3,7,94,8,
        7,1,8,1,8,1,9,1,9,3,9,100,8,9,1,9,1,9,1,9,3,9,105,8,9,5,9,107,8,
        9,10,9,12,9,110,9,9,1,9,0,0,10,0,2,4,6,8,10,12,14,16,18,0,1,2,0,
        9,12,14,15,116,0,20,1,0,0,0,2,36,1,0,0,0,4,39,1,0,0,0,6,44,1,0,0,
        0,8,51,1,0,0,0,10,66,1,0,0,0,12,68,1,0,0,0,14,93,1,0,0,0,16,95,1,
        0,0,0,18,99,1,0,0,0,20,29,3,2,1,0,21,26,3,12,6,0,22,25,3,6,3,0,23,
        25,3,8,4,0,24,22,1,0,0,0,24,23,1,0,0,0,25,28,1,0,0,0,26,24,1,0,0,
        0,26,27,1,0,0,0,27,30,1,0,0,0,28,26,1,0,0,0,29,21,1,0,0,0,30,31,
        1,0,0,0,31,29,1,0,0,0,31,32,1,0,0,0,32,1,1,0,0,0,33,35,3,4,2,0,34,
        33,1,0,0,0,35,38,1,0,0,0,36,34,1,0,0,0,36,37,1,0,0,0,37,3,1,0,0,
        0,38,36,1,0,0,0,39,40,5,1,0,0,40,41,5,14,0,0,41,42,5,2,0,0,42,43,
        5,14,0,0,43,5,1,0,0,0,44,47,5,14,0,0,45,46,5,16,0,0,46,48,3,10,5,
        0,47,45,1,0,0,0,48,49,1,0,0,0,49,47,1,0,0,0,49,50,1,0,0,0,50,7,1,
        0,0,0,51,54,5,14,0,0,52,53,5,17,0,0,53,55,3,10,5,0,54,52,1,0,0,0,
        55,56,1,0,0,0,56,54,1,0,0,0,56,57,1,0,0,0,57,9,1,0,0,0,58,59,5,14,
        0,0,59,60,5,3,0,0,60,61,3,18,9,0,61,62,5,4,0,0,62,67,1,0,0,0,63,
        64,5,14,0,0,64,65,5,3,0,0,65,67,5,4,0,0,66,58,1,0,0,0,66,63,1,0,
        0,0,67,11,1,0,0,0,68,69,5,14,0,0,69,72,5,5,0,0,70,73,3,16,8,0,71,
        73,3,14,7,0,72,70,1,0,0,0,72,71,1,0,0,0,73,13,1,0,0,0,74,75,5,6,
        0,0,75,94,5,7,0,0,76,79,5,6,0,0,77,80,3,16,8,0,78,80,3,14,7,0,79,
        77,1,0,0,0,79,78,1,0,0,0,80,88,1,0,0,0,81,84,5,8,0,0,82,85,3,16,
        8,0,83,85,3,14,7,0,84,82,1,0,0,0,84,83,1,0,0,0,85,87,1,0,0,0,86,
        81,1,0,0,0,87,90,1,0,0,0,88,86,1,0,0,0,88,89,1,0,0,0,89,91,1,0,0,
        0,90,88,1,0,0,0,91,92,5,7,0,0,92,94,1,0,0,0,93,74,1,0,0,0,93,76,
        1,0,0,0,94,15,1,0,0,0,95,96,7,0,0,0,96,17,1,0,0,0,97,100,3,16,8,
        0,98,100,3,14,7,0,99,97,1,0,0,0,99,98,1,0,0,0,100,108,1,0,0,0,101,
        104,5,8,0,0,102,105,3,16,8,0,103,105,3,14,7,0,104,102,1,0,0,0,104,
        103,1,0,0,0,105,107,1,0,0,0,106,101,1,0,0,0,107,110,1,0,0,0,108,
        106,1,0,0,0,108,109,1,0,0,0,109,19,1,0,0,0,110,108,1,0,0,0,15,24,
        26,31,36,49,56,66,72,79,84,88,93,99,104,108
    ]

class ExprParser ( Parser ):

    grammarFileName = "Expr.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'from'", "'import'", "'('", "')'", "'='", 
                     "'['", "']'", "','" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "INT", "FLOAT", "CHAR", "STRING", "WS", 
                      "NAME", "BOOL", "SPIPE", "DPIPE" ]

    RULE_prog = 0
    RULE_imports = 1
    RULE_import_statement = 2
    RULE_single_pipe_statement = 3
    RULE_double_pipe_statement = 4
    RULE_function_call = 5
    RULE_assignment = 6
    RULE_array = 7
    RULE_value = 8
    RULE_args = 9

    ruleNames =  [ "prog", "imports", "import_statement", "single_pipe_statement", 
                   "double_pipe_statement", "function_call", "assignment", 
                   "array", "value", "args" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    INT=9
    FLOAT=10
    CHAR=11
    STRING=12
    WS=13
    NAME=14
    BOOL=15
    SPIPE=16
    DPIPE=17

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def imports(self):
            return self.getTypedRuleContext(ExprParser.ImportsContext,0)


        def assignment(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ExprParser.AssignmentContext)
            else:
                return self.getTypedRuleContext(ExprParser.AssignmentContext,i)


        def single_pipe_statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ExprParser.Single_pipe_statementContext)
            else:
                return self.getTypedRuleContext(ExprParser.Single_pipe_statementContext,i)


        def double_pipe_statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ExprParser.Double_pipe_statementContext)
            else:
                return self.getTypedRuleContext(ExprParser.Double_pipe_statementContext,i)


        def getRuleIndex(self):
            return ExprParser.RULE_prog

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProg" ):
                listener.enterProg(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProg" ):
                listener.exitProg(self)




    def prog(self):

        localctx = ExprParser.ProgContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_prog)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 20
            self.imports()
            self.state = 29 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 21
                self.assignment()
                self.state = 26
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,1,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 24
                        self._errHandler.sync(self)
                        la_ = self._interp.adaptivePredict(self._input,0,self._ctx)
                        if la_ == 1:
                            self.state = 22
                            self.single_pipe_statement()
                            pass

                        elif la_ == 2:
                            self.state = 23
                            self.double_pipe_statement()
                            pass

                 
                    self.state = 28
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,1,self._ctx)

                self.state = 31 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==14):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ImportsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def import_statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ExprParser.Import_statementContext)
            else:
                return self.getTypedRuleContext(ExprParser.Import_statementContext,i)


        def getRuleIndex(self):
            return ExprParser.RULE_imports

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterImports" ):
                listener.enterImports(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitImports" ):
                listener.exitImports(self)




    def imports(self):

        localctx = ExprParser.ImportsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_imports)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 36
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==1:
                self.state = 33
                self.import_statement()
                self.state = 38
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Import_statementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NAME(self, i:int=None):
            if i is None:
                return self.getTokens(ExprParser.NAME)
            else:
                return self.getToken(ExprParser.NAME, i)

        def getRuleIndex(self):
            return ExprParser.RULE_import_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterImport_statement" ):
                listener.enterImport_statement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitImport_statement" ):
                listener.exitImport_statement(self)




    def import_statement(self):

        localctx = ExprParser.Import_statementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_import_statement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 39
            self.match(ExprParser.T__0)
            self.state = 40
            self.match(ExprParser.NAME)
            self.state = 41
            self.match(ExprParser.T__1)
            self.state = 42
            self.match(ExprParser.NAME)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Single_pipe_statementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NAME(self):
            return self.getToken(ExprParser.NAME, 0)

        def SPIPE(self, i:int=None):
            if i is None:
                return self.getTokens(ExprParser.SPIPE)
            else:
                return self.getToken(ExprParser.SPIPE, i)

        def function_call(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ExprParser.Function_callContext)
            else:
                return self.getTypedRuleContext(ExprParser.Function_callContext,i)


        def getRuleIndex(self):
            return ExprParser.RULE_single_pipe_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSingle_pipe_statement" ):
                listener.enterSingle_pipe_statement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSingle_pipe_statement" ):
                listener.exitSingle_pipe_statement(self)




    def single_pipe_statement(self):

        localctx = ExprParser.Single_pipe_statementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_single_pipe_statement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 44
            self.match(ExprParser.NAME)
            self.state = 47 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 45
                self.match(ExprParser.SPIPE)
                self.state = 46
                self.function_call()
                self.state = 49 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==16):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Double_pipe_statementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NAME(self):
            return self.getToken(ExprParser.NAME, 0)

        def DPIPE(self, i:int=None):
            if i is None:
                return self.getTokens(ExprParser.DPIPE)
            else:
                return self.getToken(ExprParser.DPIPE, i)

        def function_call(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ExprParser.Function_callContext)
            else:
                return self.getTypedRuleContext(ExprParser.Function_callContext,i)


        def getRuleIndex(self):
            return ExprParser.RULE_double_pipe_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDouble_pipe_statement" ):
                listener.enterDouble_pipe_statement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDouble_pipe_statement" ):
                listener.exitDouble_pipe_statement(self)




    def double_pipe_statement(self):

        localctx = ExprParser.Double_pipe_statementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_double_pipe_statement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 51
            self.match(ExprParser.NAME)
            self.state = 54 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 52
                self.match(ExprParser.DPIPE)
                self.state = 53
                self.function_call()
                self.state = 56 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==17):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Function_callContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NAME(self):
            return self.getToken(ExprParser.NAME, 0)

        def args(self):
            return self.getTypedRuleContext(ExprParser.ArgsContext,0)


        def getRuleIndex(self):
            return ExprParser.RULE_function_call

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFunction_call" ):
                listener.enterFunction_call(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFunction_call" ):
                listener.exitFunction_call(self)




    def function_call(self):

        localctx = ExprParser.Function_callContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_function_call)
        try:
            self.state = 66
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 58
                self.match(ExprParser.NAME)
                self.state = 59
                self.match(ExprParser.T__2)
                self.state = 60
                self.args()
                self.state = 61
                self.match(ExprParser.T__3)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 63
                self.match(ExprParser.NAME)
                self.state = 64
                self.match(ExprParser.T__2)
                self.state = 65
                self.match(ExprParser.T__3)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignmentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NAME(self):
            return self.getToken(ExprParser.NAME, 0)

        def value(self):
            return self.getTypedRuleContext(ExprParser.ValueContext,0)


        def array(self):
            return self.getTypedRuleContext(ExprParser.ArrayContext,0)


        def getRuleIndex(self):
            return ExprParser.RULE_assignment

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAssignment" ):
                listener.enterAssignment(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAssignment" ):
                listener.exitAssignment(self)




    def assignment(self):

        localctx = ExprParser.AssignmentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_assignment)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 68
            self.match(ExprParser.NAME)
            self.state = 69
            self.match(ExprParser.T__4)
            self.state = 72
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [9, 10, 11, 12, 14, 15]:
                self.state = 70
                self.value()
                pass
            elif token in [6]:
                self.state = 71
                self.array()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def value(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ExprParser.ValueContext)
            else:
                return self.getTypedRuleContext(ExprParser.ValueContext,i)


        def array(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ExprParser.ArrayContext)
            else:
                return self.getTypedRuleContext(ExprParser.ArrayContext,i)


        def getRuleIndex(self):
            return ExprParser.RULE_array

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArray" ):
                listener.enterArray(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArray" ):
                listener.exitArray(self)




    def array(self):

        localctx = ExprParser.ArrayContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_array)
        self._la = 0 # Token type
        try:
            self.state = 93
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 74
                self.match(ExprParser.T__5)
                self.state = 75
                self.match(ExprParser.T__6)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 76
                self.match(ExprParser.T__5)
                self.state = 79
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [9, 10, 11, 12, 14, 15]:
                    self.state = 77
                    self.value()
                    pass
                elif token in [6]:
                    self.state = 78
                    self.array()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 88
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==8:
                    self.state = 81
                    self.match(ExprParser.T__7)
                    self.state = 84
                    self._errHandler.sync(self)
                    token = self._input.LA(1)
                    if token in [9, 10, 11, 12, 14, 15]:
                        self.state = 82
                        self.value()
                        pass
                    elif token in [6]:
                        self.state = 83
                        self.array()
                        pass
                    else:
                        raise NoViableAltException(self)

                    self.state = 90
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 91
                self.match(ExprParser.T__6)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT(self):
            return self.getToken(ExprParser.INT, 0)

        def FLOAT(self):
            return self.getToken(ExprParser.FLOAT, 0)

        def STRING(self):
            return self.getToken(ExprParser.STRING, 0)

        def BOOL(self):
            return self.getToken(ExprParser.BOOL, 0)

        def CHAR(self):
            return self.getToken(ExprParser.CHAR, 0)

        def NAME(self):
            return self.getToken(ExprParser.NAME, 0)

        def getRuleIndex(self):
            return ExprParser.RULE_value

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValue" ):
                listener.enterValue(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValue" ):
                listener.exitValue(self)




    def value(self):

        localctx = ExprParser.ValueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_value)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 95
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 56832) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def value(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ExprParser.ValueContext)
            else:
                return self.getTypedRuleContext(ExprParser.ValueContext,i)


        def array(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ExprParser.ArrayContext)
            else:
                return self.getTypedRuleContext(ExprParser.ArrayContext,i)


        def getRuleIndex(self):
            return ExprParser.RULE_args

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArgs" ):
                listener.enterArgs(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArgs" ):
                listener.exitArgs(self)




    def args(self):

        localctx = ExprParser.ArgsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_args)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 99
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [9, 10, 11, 12, 14, 15]:
                self.state = 97
                self.value()
                pass
            elif token in [6]:
                self.state = 98
                self.array()
                pass
            else:
                raise NoViableAltException(self)

            self.state = 108
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==8:
                self.state = 101
                self.match(ExprParser.T__7)
                self.state = 104
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [9, 10, 11, 12, 14, 15]:
                    self.state = 102
                    self.value()
                    pass
                elif token in [6]:
                    self.state = 103
                    self.array()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 110
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





