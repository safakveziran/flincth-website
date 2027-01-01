class Object
  def tainted?; false; end unless method_defined?(:tainted?)
  def taint; self; end unless method_defined?(:taint)
  def untaint; self; end unless method_defined?(:untaint)
end
class File
  class << self
    alias_method :exists?, :exist? unless method_defined?(:exists?)
  end
end
class Dir
  class << self
    alias_method :exists?, :exist? unless method_defined?(:exists?)
  end
end
