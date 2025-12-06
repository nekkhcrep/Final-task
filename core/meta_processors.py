from typing import Dict, Type, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class ProcessorRegistry(type):
    """Processor registration metaclass"""
    
    # Store all registered processors
    _processors: Dict[str, Type] = {}
    
    def __new__(mcs, name: str, bases: tuple, attrs: dict) -> Type:
        """Automatically register when creating class"""
        # Create class
        cls = super().__new__(mcs, name, bases, attrs)
        
        # Register if not base class
        if name != 'BaseProcessor':
            processor_name = attrs.get('processor_name', name.lower())
            mcs._processors[processor_name] = cls
            logger.info(f"Processor '{processor_name}' registered: {cls.__name__}")
        
        return cls
    
    @classmethod
    def get_processor(mcs, name: str) -> Type:
        """Get processor class"""
        if name not in mcs._processors:
            raise ValueError(f"Processor '{name}' does not exist")
        return mcs._processors[name]
    
    @classmethod
    def list_processors(mcs) -> Dict[str, Type]:
        """List all registered processors"""
        return mcs._processors.copy()


class BaseProcessor(metaclass=ProcessorRegistry):
    """Base processor class"""
    
    processor_name: str = "base"
    
    def process(self, data: Any) -> Any:
        """Abstract method for processing data"""
        raise NotImplementedError("Subclasses must implement process method")
    
    def validate(self, data: Any) -> bool:
        """Method for validating data"""
        return True


class DataProcessor(BaseProcessor):
    """Data processor"""
    
    processor_name = "data_processor"
    
    def process(self, data: Any) -> Any:
        """Process data"""
        if not self.validate(data):
            raise ValueError("Data validation failed")
        return data


class FilterProcessor(BaseProcessor):
    """Filter processor"""
    
    processor_name = "filter"
    
    def __init__(self, condition):
        self.condition = condition
    
    def process(self, data: list) -> list:
        """Filter data based on condition"""
        return list(filter(self.condition, data))
    
    def validate(self, data: Any) -> bool:
        """Validate data is iterable"""
        return hasattr(data, '__iter__') and not isinstance(data, (str, dict))


class TransformProcessor(BaseProcessor):
    """Transform processor"""
    
    processor_name = "transform"
    
    def __init__(self, func):
        self.func = func
    
    def process(self, data: list) -> list:
        """Transform data"""
        return list(map(self.func, data))
    
    def validate(self, data: Any) -> bool:
        """Validate data is iterable"""
        return hasattr(data, '__iter__') and not isinstance(data, (str, dict))


class ReduceProcessor(BaseProcessor):
    """Reduce processor"""
    
    processor_name = "reduce"
    
    def __init__(self, func, initializer=None):
        self.func = func
        self.initializer = initializer
    
    def process(self, data: list) -> Any:
        """Reduce data"""
        from functools import reduce
        if self.initializer is not None:
            return reduce(self.func, data, self.initializer)
        return reduce(self.func, data)
    
    def validate(self, data: Any) -> bool:
        """Validate data is iterable and not empty (unless initializer is provided)"""
        is_iterable = hasattr(data, '__iter__') and not isinstance(data, (str, dict))
        if self.initializer is None:
            return is_iterable and len(list(data)) > 0
        return is_iterable