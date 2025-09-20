from typing import Dict, Any, Optional, Generator, BinaryIO
import json
import pandas as pd
from pathlib import Path
import asyncio
from functools import lru_cache
import aiofiles
from Errors import File_Operation_Error

class File_Manager:

    """
    Manages optimized file operations with caching and async support.

    Attributes:
        Cache_Size (int): Maximum number of files to cache.
        Chunk_Size (int): Size of chunks for reading large files.
        Buffer_Size (int): Size of buffer for file operations.
    
    """

    def __init__(
        self, 
        Cache_Size: int = 32, 
        Chunk_Size: int = 8192,
        Buffer_Size: int = 65536
    ):
        self.Cache_Size = Cache_Size
        self.Chunk_Size = Chunk_Size
        self.Buffer_Size = Buffer_Size
        self._File_Cache: Dict[str, Any] = {}

    @lru_cache(maxsize=32)
    def Read_Json_File(self, File_Path: str) -> Dict[str, Any]:

        """
        Reads and caches JSON file content.

        Args:
            File_Path (str): Path to the JSON file.

        Returns:
            Dict[str, Any]: Parsed JSON content.

        Example:
            Data = File_Manager.Read_Json_File("config.json")
        
        """
        
        try:
            with open(File_Path, 'r', encoding='utf-8') as File:
                return json.load(File)
        except Exception as Error:
            raise File_Operation_Error(
                f"Error reading JSON file: {str(Error)}",
                File_Path,
                "READ"
            )

    async def Write_Json_File(
        self, 
        File_Path: str, 
        Data: Dict[str, Any]
    ) -> None:
        
        """
        Asynchronously writes data to a JSON file.

        Args:
            File_Path (str): Path to the JSON file.
            Data (Dict[str, Any]): Data to write.

        Example:
            await File_Manager.Write_Json_File("config.json", data_dict)
        
        """
        
        try:
            async with aiofiles.open(
                File_Path, 
                'w', 
                encoding='utf-8'
            ) as File:
                Json_String = json.dumps(
                    Data, 
                    indent=4, 
                    ensure_ascii=False
                )
                await File.write(Json_String)
                
            # Invalidate cache
            self.Read_Json_File.cache_clear()
            
        except Exception as Error:
            raise File_Operation_Error(
                f"Error writing JSON file: {str(Error)}",
                File_Path,
                "WRITE"
            )

    def Read_Large_File_In_Chunks(
        self, 
        File_Path: str
    ) -> Generator[bytes, None, None]:
        
        """
        Reads a large file in chunks to optimize memory usage.

        Args:
            File_Path (str): Path to the large file.

        Yields:
            Generator[bytes, None, None]: File content chunks.

        Example:
            for Chunk in File_Manager.Read_Large_File_In_Chunks("big.dat"):
                process_chunk(Chunk)
        
        """
        
        try:
            with open(
                File_Path, 
                'rb', 
                buffering=self.Buffer_Size
            ) as File:
                while True:
                    Chunk = File.read(self.Chunk_Size)
                    if not Chunk:
                        break
                    yield Chunk
        except Exception as Error:
            raise File_Operation_Error(
                f"Error reading file in chunks: {str(Error)}",
                File_Path,
                "READ"
            )

    @lru_cache(maxsize=16)
    def Read_Excel_File(
        self, 
        File_Path: str, 
        Sheet_Name: Optional[str] = None
    ) -> pd.DataFrame:
        
        """
        Reads and caches Excel file content.

        Args:
            File_Path (str): Path to the Excel file.
            Sheet_Name (str, optional): Specific sheet to read.

        Returns:
            pd.DataFrame: Excel content as DataFrame.

        Example:
            DF = File_Manager.Read_Excel_File("data.xlsx", "Sheet1")
        
        """
        
        try:
            result = pd.read_excel(
                File_Path, 
                sheet_name=Sheet_Name
            )
            if isinstance(result, dict):
                raise File_Operation_Error(
                    "Multiple sheets found, expected a single sheet.",
                    File_Path,
                    "READ"
                )
            return result
        except Exception as Error:
            raise File_Operation_Error(
                f"Error reading Excel file: {str(Error)}",
                File_Path,
                "READ"
            )

    async def Save_Excel_File(
        self, 
        DataFrame: pd.DataFrame, 
        File_Path: str
    ) -> None:
        
        """
        Asynchronously saves DataFrame to Excel file.

        Args:
            DataFrame (pd.DataFrame): Data to save.
            File_Path (str): Path to save the Excel file.

        Example:
            await File_Manager.Save_Excel_File(df, "output.xlsx")
        
        """
        
        try:
            # Run Excel write operation in thread pool
            await asyncio.get_event_loop().run_in_executor(
                None,
                lambda: DataFrame.to_excel(
                    File_Path, 
                    index=False
                )
            )
            
            # Invalidate cache
            self.Read_Excel_File.cache_clear()
            
        except Exception as Error:
            raise File_Operation_Error(
                f"Error saving Excel file: {str(Error)}",
                File_Path,
                "WRITE"
            )

    def Clear_Cache(self) -> None:

        """
        Clears all cached file content.

        Example:
            File_Manager.Clear_Cache()
        
        """
        
        self.Read_Json_File.cache_clear()
        self.Read_Excel_File.cache_clear()
        self._File_Cache.clear()

    def Get_File_Size(self, File_Path: str) -> int:

        """
        Gets the size of a file in bytes.

        Args:
            File_Path (str): Path to the file.

        Returns:
            int: Size of the file in bytes.

        Example:
            Size = File_Manager.Get_File_Size("data.xlsx")
        
        """
        
        try:
            return Path(File_Path).stat().st_size
        except Exception as Error:
            raise File_Operation_Error(
                f"Error getting file size: {str(Error)}",
                File_Path,
                "READ"
            )

    def Is_Large_File(
        self, 
        File_Path: str, 
        Threshold_Bytes: int = 10_485_760
    ) -> bool:
        
        """
        Checks if a file is considered large (> threshold).

        Args:
            File_Path (str): Path to the file.
            Threshold_Bytes (int): Size threshold in bytes.

        Returns:
            bool: True if file is large, False otherwise.

        Example:
            Is_Large = File_Manager.Is_Large_File("data.xlsx", 50_000_000)
        
        """
        
        return self.Get_File_Size(File_Path) > Threshold_Bytes